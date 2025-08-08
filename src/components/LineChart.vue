<template>
  <div class="p-4 max-w-4xl mx-auto">
    <div class="mb-6">
      <h2 class="text-2xl font-bold mb-2">{{ canteenName }} - Feedback por Dia</h2>
      
      <!-- Range Slider -->
      <div class="mb-4">
        <label class="block text-sm font-medium mb-2">
          Range de dados: {{ pontoInicio + 1 }} - {{ pontoFim + 1 }} ({{ pontoFim - pontoInicio + 1 }} dias)
        </label>
        <div class="flex items-center gap-4">
          <span class="text-sm">Início</span>
          <input 
            type="range" 
            v-model.number="pontoInicio" 
            :min="0" 
            :max="maxPontos - 1"
            class="flex-1"
            @input="atualizarGrafico"
          />
          <input 
            type="range" 
            v-model.number="pontoFim" 
            :min="pontoInicio + 1" 
            :max="maxPontos"
            class="flex-1"
            @input="atualizarGrafico"
          />
          <span class="text-sm">Fim</span>
        </div>
      </div>
    </div>
    
    <!-- Container do gráfico -->
    <div class="chart-container" style="height: 400px;">
      <Line :data="chartData" :options="chartOptions" />
    </div>
    
    <!-- Info adicional -->
    <div class="mt-4 text-sm text-gray-600">
      <p>Total de dias com feedback: {{ dadosPorDia.length }}</p>
      <p>Período: {{ periodoInicio }} até {{ periodoFim }}</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed, defineProps, watch } from 'vue'
import { Line } from 'vue-chartjs'
import {
  Chart as ChartJS,
  Title,
  Tooltip,
  Legend,
  LineElement,
  CategoryScale,
  LinearScale,
  PointElement,
} from 'chart.js'

ChartJS.register(Title, Tooltip, Legend, LineElement, CategoryScale, LinearScale, PointElement)

// Props
const props = defineProps({
  canteen_prop: {
    type: Object,
    required: true
  }
})

// Computed para acessar o nome da cantina de forma reativa
const canteenName = computed(() => {
  return props.canteen_prop?.name || 'Cantina'
})
const feedbacks = computed(() => {
  return props.canteen_prop?.feedbacks || []
})

const pontoInicio = ref(0)
const pontoFim = ref(10)
const dadosPorDia = ref([])

// Computed para informações do período
const periodoInicio = computed(() => {
  return dadosPorDia.value.length > 0 ? dadosPorDia.value[0].data : 'N/A'
})

const periodoFim = computed(() => {
  return dadosPorDia.value.length > 0 ? dadosPorDia.value[dadosPorDia.value.length - 1].data : 'N/A'
})

// Computed para o máximo de pontos (dias)
const maxPontos = computed(() => {
  return Math.max(dadosPorDia.value.length, 1)
})

const chartData = ref({
  labels: [],
  datasets: []
})

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      position: 'top',
    },
    tooltip: {
      mode: 'index',
      intersect: false,
      callbacks: {
        afterLabel: function(context) {
          const dataIndex = context.dataIndex + pontoInicio.value
          const dadosDia = dadosPorDia.value[dataIndex]
          if (dadosDia) {
            return `Feedbacks do dia: ${dadosDia.totalFeedbacks}`
          }
          return ''
        }
      }
    }
  },
  scales: {
    y: {
      min: 1,
      max: 6,
      ticks: {
        stepSize: 1,
        callback: function(value) {
          const emojis = {1: '😞', 2: '😕', 3: '😐', 4: '🙂', 5: '😊', 6: '😍'}
          return `${value} ${emojis[value] || ''}`
        }
      },
      title: {
        display: true,
        text: 'Pontuação Média'
      }
    },
    x: {
      title: {
        display: true,
        text: 'Data'
      }
    }
  },
  interaction: {
    mode: 'nearest',
    axis: 'x',
    intersect: false
  }
}

// Função para converter timestamp para data válida
function converterTimestamp(timestamp) {
  if (!timestamp) return null
  
  let data
  
  // Verificar se é formato Firestore { seconds: ..., nanoseconds: ... }
  if (typeof timestamp === 'object' && timestamp.seconds !== undefined) {
    // Firestore timestamp: converter seconds para milissegundos
    data = new Date(timestamp.seconds * 1000)
  } else if (typeof timestamp === 'string') {
    // Se for string, tentar converter
    data = new Date(timestamp)
  } else if (typeof timestamp === 'number') {
    // Se for número, verificar se está em segundos ou milissegundos
    if (timestamp < 10000000000) {
      // Provavelmente em segundos, converter para milissegundos
      data = new Date(timestamp * 1000)
    } else {
      // Provavelmente já em milissegundos
      data = new Date(timestamp)
    }
  } else {
    return null
  }
  
  // Verificar se a data é válida
  if (isNaN(data.getTime())) {
    return null
  }
  
  return data
}

// Função para agrupar feedbacks por dia e calcular médias
function processarDadosPorDia() {
  if (!feedbacks.value || feedbacks.value.length === 0) {
    dadosPorDia.value = []
    return
  }

  // Agrupar feedbacks por data
  const feedbacksPorDia = {}

  feedbacks.value.forEach(feedback => {
    // Obter timestamp diretamente do feedback (formato Firestore)
    const timestamp = feedback.timestamp
    
    if (!timestamp) {
      console.warn('Feedback sem timestamp:', feedback)
      return
    }

    const data = converterTimestamp(timestamp)
    if (!data) {
      console.warn('Timestamp inválido:', timestamp)
      return
    }

    const dataString = data.toISOString().split('T')[0] // YYYY-MM-DD
    const dataFormatada = data.toLocaleDateString('pt-BR') // DD/MM/YYYY

    if (!feedbacksPorDia[dataString]) {
      feedbacksPorDia[dataString] = {
        data: dataFormatada,
        dataOriginal: dataString,
        feedbacks: [],
        agilidade: [],
        limpeza: [],
        qualidade: []
      }
    }

    // Extrair pontuações com validação
    const agilidadeScore = feedback.answers?.find(answer => 
      answer.question === "Agilidade no atendimento")?.score
    const limpezaScore = feedback.answers?.find(answer => 
      answer.question === "Limpeza e organização")?.score
    const qualidadeScore = feedback.answers?.find(answer => 
      answer.question === "Qualidade da refeição")?.score

    feedbacksPorDia[dataString].feedbacks.push(feedback)
    
    if (agilidadeScore && typeof agilidadeScore === 'number') {
      feedbacksPorDia[dataString].agilidade.push(agilidadeScore)
    }
    if (limpezaScore && typeof limpezaScore === 'number') {
      feedbacksPorDia[dataString].limpeza.push(limpezaScore)
    }
    if (qualidadeScore && typeof qualidadeScore === 'number') {
      feedbacksPorDia[dataString].qualidade.push(qualidadeScore)
    }
  })

  // Converter para array e calcular médias
  const diasComDados = Object.keys(feedbacksPorDia)
  
  if (diasComDados.length === 0) {
    console.warn('Nenhum feedback com timestamp válido encontrado')
    dadosPorDia.value = []
    return
  }

  dadosPorDia.value = diasComDados
    .sort() // Ordenar por data
    .map(dataString => {
      const dadosDia = feedbacksPorDia[dataString]
      
      const calcularMedia = (scores) => {
        if (!scores || scores.length === 0) return null
        const soma = scores.reduce((sum, score) => sum + score, 0)
        return soma / scores.length
      }

      return {
        data: dadosDia.data,
        dataOriginal: dadosDia.dataOriginal,
        totalFeedbacks: dadosDia.feedbacks.length,
        agilidadeMedia: calcularMedia(dadosDia.agilidade),
        limpezaMedia: calcularMedia(dadosDia.limpeza),
        qualidadeMedia: calcularMedia(dadosDia.qualidade)
      }
    })

  console.log('Dados processados por dia:', dadosPorDia.value)

  // Ajustar faixa de exibição inicial
  pontoInicio.value = 0
  pontoFim.value = Math.min(10, dadosPorDia.value.length)
}

function atualizarGrafico() {
  if (dadosPorDia.value.length === 0) {
    chartData.value = {
      labels: [],
      datasets: []
    }
    return
  }

  // Garantir que pontoFim não seja menor que pontoInicio
  if (pontoFim.value <= pontoInicio.value) {
    pontoFim.value = pontoInicio.value + 1
  }

  const inicio = pontoInicio.value
  const fim = pontoFim.value
  const dadosSlice = dadosPorDia.value.slice(inicio, fim)

  chartData.value = {
    labels: dadosSlice.map(dado => dado.data),
    datasets: [
      {
        label: 'Agilidade no Atendimento',
        data: dadosSlice.map(dado => dado.agilidadeMedia ? Math.round(dado.agilidadeMedia * 100) / 100 : null),
        borderColor: '#3b82f6',
        backgroundColor: '#3b82f6',
        tension: 0.3,
        pointRadius: 6,
        pointHoverRadius: 8,
        spanGaps: true
      },
      {
        label: 'Limpeza e Organização',
        data: dadosSlice.map(dado => dado.limpezaMedia ? Math.round(dado.limpezaMedia * 100) / 100 : null),
        borderColor: '#10b981',
        backgroundColor: '#10b981',
        tension: 0.3,
        pointRadius: 6,
        pointHoverRadius: 8,
        spanGaps: true
      },
      {
        label: 'Qualidade da Refeição',
        data: dadosSlice.map(dado => dado.qualidadeMedia ? Math.round(dado.qualidadeMedia * 100) / 100 : null),
        borderColor: '#f59e0b',
        backgroundColor: '#f59e0b',
        tension: 0.3,
        pointRadius: 6,
        pointHoverRadius: 8,
        spanGaps: true
      }
    ]
  }
}

// Watch para reagir a mudanças na prop canteen_prop
watch(() => props.canteen_prop, (newValue) => {
  if (newValue) {
    console.log('Cantina atualizada:', newValue.name)
    processarDadosPorDia()
    atualizarGrafico()
  }
}, { immediate: true })

// Carregar dados quando o componente for montado
onMounted(() => {
  if (props.canteen_prop) {
    processarDadosPorDia()
    atualizarGrafico()
  }
})
</script>

<style scoped>
.chart-container {
  position: relative;
}

/* Estilizar os sliders */
input[type="range"] {
  height: 6px;
  border-radius: 3px;
  background: #e5e7eb;
  outline: none;
}

input[type="range"]::-webkit-slider-thumb {
  appearance: none;
  width: 20px;
  height: 20px;
  border-radius: 50%;
  background: #3b82f6;
  cursor: pointer;
  box-shadow: 0 2px 4px rgba(0,0,0,0.2);
}

input[type="range"]::-moz-range-thumb {
  width: 20px;
  height: 20px;
  border-radius: 50%;
  background: #3b82f6;
  cursor: pointer;
  border: none;
  box-shadow: 0 2px 4px rgba(0,0,0,0.2);
}
</style>