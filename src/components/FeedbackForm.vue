<template>
  <div class="container">
    <div v-for="(question, index) in questions" :key="index" class="question">
      <div class="question-title">{{ question.text }}</div>
      <div class="emojis">
        <div v-for="(emoji, emojiIndex) in emojis"
             :key="emojiIndex"
             class="emoji"
             :class="{ selected: answers[index] === emojiIndex }"
             @click="selectEmoji(index, emojiIndex)">
          {{ emoji }}
        </div>
      </div>
    </div>
    <button @click="submitFeedback" :disabled="!isFormValid">✅ ENVIAR FEEDBACK</button>
  </div>
</template>

<script>
import { ref, computed } from 'vue';
import { collection, addDoc } from 'firebase/firestore';
import { getAuth } from 'firebase/auth';
import { db } from "@/services/firebase";
import { useCanteenStore } from '@/store/canteen';

export default {
  name: "FeedbackForm",
  setup() {
    const { selectedCanteen } = useCanteenStore();
    const auth = getAuth();

    const questions = ref([
      { text: "Agilidade no atendimento" },
      { text: "Limpeza e organização" },
      { text: "Qualidade da refeição" }
    ]);

    const emojis = ref(['😡', '😞', '😐', '🙂', '😃', '😍']);
    const answers = ref([null, null, null]);

    const isFormValid = computed(() => {
      return answers.value.every(answer => answer !== null);
    });

    const selectEmoji = (questionIndex, emojiIndex) => {
      answers.value[questionIndex] = emojiIndex;
    };

    const submitFeedback = async () => {
      if (!isFormValid.value) return;

      try {
        const currentUser = auth.currentUser;
        
        if (!currentUser) {
          alert("Usuário não autenticado. Faça login novamente.");
          return;
        }

        if (!selectedCanteen.value) {
          alert("Nenhuma cantina selecionada. Configure uma cantina no painel administrativo.");
          return;
        }

        await addDoc(collection(db, "feedbacks"), {
          answers: answers.value.map((answer, index) => ({
            question: questions.value[index].text,
            emoji: emojis.value[answer],
            score: answer + 1 // Score de 1 a 6
          })),
          timestamp: new Date(),
          canteen: {
            id: selectedCanteen.value.id,
            name: selectedCanteen.value.name
          },
          user: {
            uid: currentUser.uid,
            email: currentUser.email || null
          }
        });

        alert("Feedback enviado com sucesso!");
        answers.value = [null, null, null];
      } catch (error) {
        console.error("Erro ao enviar feedback: ", error);
        alert("Erro ao enviar feedback. Tente novamente.");
      }
    };

    return {
      questions,
      emojis,
      answers,
      isFormValid,
      selectEmoji,
      submitFeedback
    };
  }
};
</script>

<style scoped>
.container {
  max-width: min(600px, 90vw);
  width: 100%;
  background: #fff;
  border-radius: 12px;
  padding: clamp(1rem, 3vw, 2rem);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
  margin: 1rem;
}

.question {
  margin-bottom: 1.5rem;
}

.question-title {
  font-size: min(1.1rem, 4vw);
  font-weight: 600;
  margin-bottom: 0.8rem;
}

.emojis {
  display: flex;
  justify-content: space-between;
  gap: 10px;
  font-size: min(1.8rem, 5vw);
}

.emoji {
  cursor: pointer;
  transition: transform 0.2s;
}

.emoji:hover {
  transform: scale(1.2);
}

.emoji.selected {
  border-bottom: 3px solid #00b894;
  transform: scale(1.2);
}

button {
  width: 100%;
  padding: clamp(0.5rem, 2vw, 1rem);
  background-color: #00b894;
  color: white;
  border: none;
  border-radius: 8px;
  font-size: min(1rem, 4vw);
  cursor: pointer;
  transition: background 0.3s;
  margin-top: 0.5rem;
}

button:hover:not(:disabled) {
  background-color: #019875;
}

button:disabled {
  background-color: #ccc;
  cursor: not-allowed;
}
</style>