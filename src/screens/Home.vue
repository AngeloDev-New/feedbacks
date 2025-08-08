<template>
    <div class="home" v-if="selectedCanteen">
      <header>
        <div class="start">
          <img src="@/assets/logobpk.png" alt="Logo">
        </div>
        <h1>AVALIAÇÃO - {{ selectedCanteen.name }}</h1>
        <div class="admin-button">
          <button @click="$router.push('/login')">Administração</button>
        </div>
      </header>
      <main class="main-content">
        <FeedbackForm />
      </main>
    </div>
    <div v-else class="no-canteen">
      <h2>Nenhuma cantina selecionada</h2>
      <p>Por favor, configure uma cantina no painel administrativo.</p>
      <button @click="$router.push('/login')">Ir para Administração</button>
    </div>
  </template>
  
  <script>
  import FeedbackForm from "@/components/FeedbackForm.vue";
  import { useCanteenStore } from '@/store/canteen';
  import { onMounted, ref } from 'vue';
  import { collection, getDocs } from 'firebase/firestore';
  import { db } from '@/services/firebase';
  import { getAuth, onAuthStateChanged } from 'firebase/auth';
  import { useRouter } from 'vue-router';

  export default {
    name: "HomePage",
    components: {
      FeedbackForm,
    },
    setup() {
      const { selectedCanteen, setSelectedCanteen } = useCanteenStore();
      const router = useRouter();
      const auth = getAuth();
      const loading = ref(true);

      // Função corrigida para verificar se uma cantina está ativa para o usuário atual
      const isActiveForCurrentUser = (canteen, userUID) => {
        if (!canteen.activeUsers || !Array.isArray(canteen.activeUsers)) {
          return false;
        }
        
        // Verifica se o usuário está na lista de activeUsers (array de objetos {uid, email})
        return canteen.activeUsers.some(user => 
          user && user.uid === userUID
        );
      };

      // Função para buscar a cantina ativa do usuário
      const loadActiveCanteen = async (userUID) => {
        try {
          const querySnapshot = await getDocs(collection(db, 'canteens'));
          const canteens = querySnapshot.docs.map(doc => ({ 
            id: doc.id, 
            ...doc.data() 
          }));

          console.log('Cantinas carregadas:', canteens);
          console.log('UserUID atual:', userUID);

          // Procura a cantina que está ativa para este usuário
          const activeCanteen = canteens.find(canteen => {
            const isActive = isActiveForCurrentUser(canteen, userUID);
            console.log(`Cantina ${canteen.name} - Ativa para usuário:`, isActive);
            console.log('ActiveUsers da cantina:', canteen.activeUsers);
            return isActive;
          });

          if (activeCanteen) {
            console.log('Cantina ativa encontrada:', activeCanteen.name);
            setSelectedCanteen(activeCanteen);
          } else {
            console.log('Nenhuma cantina ativa encontrada para o usuário');
            // Limpa a cantina selecionada se não encontrar nenhuma ativa
            setSelectedCanteen(null);
          }
        } catch (error) {
          console.error("Erro ao carregar cantina ativa:", error);
          setSelectedCanteen(null);
        } finally {
          loading.value = false;
        }
      };

      // Montagem do componente
      onMounted(() => {
        onAuthStateChanged(auth, async (user) => {
          if (!user) {
            // Usuário não autenticado, redireciona para login
            console.log('Usuário não autenticado, redirecionando para login');
            router.push('/login');
            return;
          }

          console.log('Usuário autenticado:', user.email, user.uid);

          // Usuário autenticado, busca a cantina ativa para este usuário
          const userUID = user.uid;
          
          // Se ainda não tem cantina selecionada ou precisa revalidar
          if (!selectedCanteen.value) {
            console.log('Carregando cantina ativa...');
            await loadActiveCanteen(userUID);
          } else {
            // Verifica se a cantina atual ainda está ativa para este usuário
            console.log('Revalidando cantina atual...');
            if (!isActiveForCurrentUser(selectedCanteen.value, userUID)) {
              console.log('Cantina atual não está mais ativa, recarregando...');
              await loadActiveCanteen(userUID);
            } else {
              console.log('Cantina atual ainda está ativa:', selectedCanteen.value.name);
            }
          }
        });
      });

      return {
        selectedCanteen,
        loading
      };
    }
  };
  </script>
  
  <style scoped>
.home {
  font-family: "Segoe UI", sans-serif;
  background-color: #f7f9fc;
  margin: 0;
  padding: 0;
  height: 100vh;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.main-content {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  padding-top: min(80px, 15vh);
  overflow-y: auto;
  min-height: 100vh;
}

.no-canteen {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  padding: 20px;
  text-align: center;
  background-color: #f7f9fc;
}

.no-canteen h2 {
  color: #2E4254;
  font-size: min(24px, 6vw);
  margin-bottom: 1rem;
}

.no-canteen p {
  color: #666;
  margin-bottom: 2rem;
  font-size: min(16px, 4vw);
}

.no-canteen button {
  background-color: #00b894;
  color: white;
  border: none;
  padding: 12px 24px;
  border-radius: 6px;
  cursor: pointer;
  font-size: min(16px, 4vw);
  transition: background-color 0.3s;
}

.no-canteen button:hover {
  background-color: #019875;
}

header {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 1000;
  background-color: #2E4254;
  color: #fff;
  padding: clamp(0.5rem, 2vw, 1rem);
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom-left-radius: min(30px, 5vw);
  border-bottom-right-radius: min(30px, 5vw);
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  height: min(80px, 15vh);
}

.start {
  flex: 0 0 auto;
  margin-left: 15px;
}

.start img {
  width: min(100px, 20vw);
}

header h1 {
  font-size: min(20px, 4vw);
  font-weight: bold;
  margin: 0;
  text-align: center;
  flex: 1;
  padding: 0 10px;
}

.admin-button {
  flex: 0 0 auto;
  margin-right: 15px;
}

.admin-button button {
  background-color: transparent;
  border: 1px solid white;
  color: white;
  padding: 8px 16px;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.3s;
}

.admin-button button:hover {
  background-color: white;
  color: #2E4254;
}
</style>