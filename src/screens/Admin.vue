<template>
  <div class="admin">
    <header>
      <div class="start">
        <img src="@/assets/logobpk.png" alt="Logo" />
      </div>
      <h1>{{ isAdmin ? 'GERENCIAMENTO DE CANTINAS' : 'DASHBOARD CANTINA' }}</h1>
      <h4 id='email'>Usuario:</h4>
      <div class="admin-actions">
        <button @click="questionario" class="logout-btn" style="margin-right: 8px;">Questionario</button>
        <button @click="logout" class="logout-btn">Sair</button>
      </div>
    </header>

    <main class="admin-content">
      <!-- Seletor de Cantina para Admin -->
      <div v-if="isAdmin" class="card canteen-selector">
        <h2>Visualizar Feedbacks</h2>
        <div class="selector-container">
          <label for="canteen-select">Selecione uma cantina para visualizar os feedbacks:</label>
          <select 
            id="canteen-select" 
            v-model="selectedCanteenForChart" 
            @change="loadCanteenForChart"
            class="select-modern"
          >
            <option value="">Selecione uma cantina...</option>
            <option 
              v-for="canteen in canteens" 
              :key="canteen.id" 
              :value="canteen.id"
            >
              {{ canteen.name }} 
              ({{ canteen.activeUsers ? canteen.activeUsers.length : 0 }} usuários ativos)
            </option>
          </select>
          
          <div v-if="loadingChart" class="loading-chart">
            Carregando feedbacks...
          </div>
          
          <div v-if="selectedCanteenForChart && !loadingChart && ExportTarget" class="selected-canteen-info">
            <div class="canteen-stats">
              <h3>{{ ExportTarget.name }}</h3>
              <div class="stats-grid">
                <div class="stat-item">
                  <span class="stat-label">Total de Feedbacks:</span>
                  <span class="stat-value">{{ ExportTarget.feedbacks ? ExportTarget.feedbacks.length : 0 }}</span>
                </div>
                <div class="stat-item">
                  <span class="stat-label">Usuários Ativos:</span>
                  <span class="stat-value">{{ ExportTarget.activeUsers ? ExportTarget.activeUsers.length : 0 }}</span>
                </div>
                <div class="stat-item" v-if="ExportTarget.feedbacks && ExportTarget.feedbacks.length > 0">
                  <span class="stat-label">Último Feedback:</span>
                  <span class="stat-value">{{ formatDate(getLastFeedbackDate()) }}</span>
                </div>
              </div>
            </div>
          </div>
          
          <div v-if="selectedCanteenForChart && !loadingChart && (!ExportTarget || !ExportTarget.feedbacks || ExportTarget.feedbacks.length === 0)" class="no-feedbacks">
            <p>Nenhum feedback encontrado para esta cantina.</p>
          </div>
        </div>
      </div>

      <!-- Gráfico -->
      <div class="card canteens-list" v-if="ExportTarget">
        <h2>Gráfico de Feedbacks - {{ ExportTarget.name }}</h2>
        <LineChart 
          :canteen_prop='ExportTarget'
        />
      </div>

      <!-- Placeholder quando admin não selecionou cantina -->
      <div v-if="isAdmin && !ExportTarget" class="card no-chart">
        <h2>Gráfico de Feedbacks</h2>
        <div class="chart-placeholder">
          <p>Selecione uma cantina acima para visualizar os feedbacks</p>
        </div>
      </div>

      <!-- Lista de Cantinas - Apenas para Admin -->
      <div v-if="isAdmin" class="card canteens-list">
        <h2>Cantinas Cadastradas</h2>
        <div v-if="loading" class="loading">Carregando...</div>
        <div v-else-if="canteens.length === 0" class="no-canteens">
          Nenhuma cantina cadastrada
        </div>
        <div v-else class="canteens-grid">
          <div
            v-for="canteen in canteens"
            :key="canteen.id"
            class="canteen-item"
          >
            <div class="canteen-info">
              <h3>{{ canteen.name }}</h3>
              <span class="status" :class="{ active: canteen.activeUsers && canteen.activeUsers.length > 0 }">
                {{ canteen.activeUsers && canteen.activeUsers.length > 0 ? `Ativa (${canteen.activeUsers.length} usuários)` : 'Inativa' }}
              </span>
            </div>
            <div class="canteen-actions">
              <button @click="editCanteen(canteen)" class="edit-btn">
                Editar
              </button>
              <button @click="deleteCanteen(canteen.id)" class="delete-btn">
                Excluir
              </button>
              <button @click="manageUsers(canteen)" class="manage-btn">
                Gerenciar Usuários
              </button>
              <button @click="selectCanteenForChart(canteen)" class="view-btn">
                Ver Feedbacks
              </button>
            </div>
          </div>
          
          <!-- Botão para adicionar nova cantina -->
          <div class="canteen-item add-canteen">
            <div class="add-canteen-content">
              <h3>Nova Cantina</h3>
              <button @click="openAddModal" class="add-btn">
                <span>+</span> Adicionar
              </button>
            </div>
          </div>
        </div>
      </div>

      <!-- Informações da Cantina Ativa - Para usuários normais -->
      <div v-if="!isAdmin && userActiveCanteen" class="card canteen-info-card">
        <h2>Sua Cantina Ativa</h2>
        <div class="active-canteen-info">
          <h3>{{ userActiveCanteen.name }}</h3>
          <p>Status: <span class="status active">Ativa</span></p>
          <p>Feedbacks registrados: {{ userActiveCanteen.feedbacks ? userActiveCanteen.feedbacks.length : 0 }}</p>
        </div>
      </div>

      <!-- Mensagem para usuários sem cantina ativa -->
      <div v-if="!isAdmin && !userActiveCanteen" class="card no-active-canteen">
        <h2>Nenhuma Cantina Ativa</h2>
        <p>Entre em contato com o administrador para ativar uma cantina.</p>
      </div>
    </main>

    <!-- Modal para adicionar/editar cantina -->
    <editCanteen 
      :visible="showModal" 
      :editingCanteen="editingCanteen"
      :canteenForm="canteenForm"
      @close="closeModal" 
      @submit="handleSubmit"
    />

    <!-- Modal para gerenciar usuários -->
    <div v-if="showUserModal" class="modal-overlay" @click="closeUserModal">
      <div class="modal-content" @click.stop>
        <h2>Gerenciar Usuários - {{ selectedCanteen?.name }}</h2>
        
        <div class="user-management">
          <div class="add-user-section">
            <h3>Adicionar Usuário</h3>
            <input 
              v-model="newUserEmail" 
              type="email" 
              placeholder="Email do usuário"
              class="user-input"
            />
            <input 
              v-model="newUserUID" 
              type="text" 
              placeholder="UID do usuário"
              class="user-input"
            />
            <button @click="addUserToCanteen" class="add-user-btn">
              Adicionar Usuário
            </button>
          </div>

          <div class="active-users-section">
            <h3>Usuários Ativos</h3>
            <div v-if="selectedCanteenUsers.length === 0" class="no-users">
              Nenhum usuário ativo nesta cantina
            </div>
            <div v-else class="users-list">
              <div 
                v-for="user in selectedCanteenUsers" 
                :key="user.uid"
                class="user-item"
              >
                <div class="user-info">
                  <div class="user-email">{{ user.email }}</div>
                  <div class="user-uid">UID: {{ user.uid }}</div>
                </div>
                <button @click="removeUserFromCanteen(user.uid)" class="remove-user-btn">
                  Remover
                </button>
              </div>
            </div>
          </div>
        </div>

        <div class="modal-actions">
          <button @click="closeUserModal" class="cancel-btn">Fechar</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, onMounted, computed } from "vue";
import { getAuth, signOut  } from "firebase/auth";
import {
  collection,
  getDocs,
  addDoc,
  deleteDoc,
  doc,
  updateDoc,

} from "firebase/firestore";
import { db } from "@/services/firebase";
import { useRouter } from "vue-router";
import LineChart from "@/components/LineChart.vue";
import editCanteen from "@/components/editCanteen.vue";

export default {
  name: "AdminPage",
  components: {
    LineChart,
    editCanteen,
  },
  setup() {
    const router = useRouter();
    const canteens = ref([]);
    const loading = ref(true);
    const loadingChart = ref(false);
    const editingCanteen = ref(null);
    const currentUser = ref(null);
    const showModal = ref(false);
    const showUserModal = ref(false);
    const selectedCanteen = ref(null);
    const selectedCanteenUsers = ref([]);
    const newUserEmail = ref('');
    const newUserUID = ref('');
    const ExportTarget = ref(null);
    const userActiveCanteen = ref(null);
    const allUsers = ref([]);
    const selectedCanteenForChart = ref('');

    const canteenForm = ref({
      name: "",
      active: false,
    });

    // ID do administrador
    const ADMIN_UID = 'MgD6CB6MtTcuBTGSSN7xyqiS1Nr2';

    // Computed para verificar se é admin
    const isAdmin = computed(() => {
      return currentUser.value?.uid === ADMIN_UID;
    });

    // Inicializar usuário atual
    const initializeAuth = () => {
      const auth = getAuth();
      currentUser.value = auth.currentUser;
      let email = currentUser.value.email;
      document.getElementById('email').textContent = `user: ${email}`;
    };

    // Função para formatar data
    const formatDate = (date) => {
      if (!date) return 'N/A';
      return new Date(date).toLocaleDateString('pt-BR', {
        day: '2-digit',
        month: '2-digit',
        year: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
      });
    };

    // Função para obter data do último feedback
    const getLastFeedbackDate = () => {
      if (!ExportTarget.value?.feedbacks || ExportTarget.value.feedbacks.length === 0) {
        return null;
      }
      
      const dates = ExportTarget.value.feedbacks
        .map(feedback => feedback.timestamp || feedback.createdAt)
        .filter(date => date)
        .sort((a, b) => new Date(b) - new Date(a));
      
      return dates[0];
    };

    // Função para selecionar cantina para visualizar gráfico
    const selectCanteenForChart = (canteen) => {
      selectedCanteenForChart.value = canteen.id;
      loadCanteenForChart();
      
      // Scroll para o gráfico
      setTimeout(() => {
        const chartElement = document.querySelector('.card.canteens-list');
        if (chartElement) {
          chartElement.scrollIntoView({ behavior: 'smooth' });
        }
      }, 100);
    };

    // Função para carregar cantina selecionada no gráfico
    const loadCanteenForChart = async () => {
      if (!selectedCanteenForChart.value) {
        ExportTarget.value = null;
        return;
      }

      loadingChart.value = true;
      
      try {
        const selectedCanteen = canteens.value.find(canteen => canteen.id === selectedCanteenForChart.value);
        
        if (selectedCanteen) {
          await loadCanteenFeedbacks(selectedCanteen);
        }
      } catch (error) {
        console.error("Erro ao carregar cantina para gráfico:", error);
      } finally {
        loadingChart.value = false;
      }
    };

    // Carregar todos os usuários (para o admin)
    const loadAllUsers = async () => {
      try {
        const usersRef = collection(db, "users");
        const snapshot = await getDocs(usersRef);
        allUsers.value = snapshot.docs.map(doc => ({
          uid: doc.id,
          ...doc.data()
        }));
      } catch (error) {
        console.error("Erro ao carregar usuários:", error);
      }
    };
    
    const loadCanteens = async () => {
      try {
        const querySnapshot = await getDocs(collection(db, "canteens"));
        canteens.value = querySnapshot.docs.map((doc) => ({
          id: doc.id,
          ...doc.data(),
        }));

        // Para usuários normais, encontrar a cantina ativa
        if (!isAdmin.value && currentUser.value) {
          const activeCanteen = canteens.value.find(canteen => 
            canteen.activeUsers && canteen.activeUsers.some(user => user.uid === currentUser.value.uid)
          );
          
          if (activeCanteen) {
            userActiveCanteen.value = activeCanteen;
            await loadCanteenFeedbacks(activeCanteen);
          }
        }
      } catch (error) {
        console.error("Erro ao carregar cantinas:", error);
        alert("Erro ao carregar cantinas");
      } finally {
        loading.value = false;
      }
    };

    // Carregar feedbacks de uma cantina específica
    const loadCanteenFeedbacks = async (canteen) => {
      try {
        const allFeedbacks = await getFeedbacks();
        const canteenFeedbacks = allFeedbacks.filter(feedback => 
          feedback.canteen && feedback.canteen.name === canteen.name
        );

        const canteenWithFeedbacks = {
          ...canteen,
          feedbacks: canteenFeedbacks
        };

        ExportTarget.value = canteenWithFeedbacks;
        
        if (!isAdmin.value) {
          userActiveCanteen.value = canteenWithFeedbacks;
        }

        console.log(`Feedbacks carregados para ${canteen.name}:`, canteenFeedbacks.length);
      } catch (error) {
        console.error("Erro ao carregar feedbacks da cantina:", error);
      }
    };

    // Buscar todos os feedbacks
    const getFeedbacks = async () => {
      try {
        const feedbacksRef = collection(db, 'feedbacks');
        const snapshot = await getDocs(feedbacksRef);

        const feedbacks = snapshot.docs.map(doc => ({
          id: doc.id,
          ...doc.data()
        }));

        return feedbacks;
      } catch (error) {
        console.error("Erro ao carregar feedbacks:", error);
        return [];
      }
    };

    // Abrir modal para gerenciar usuários
    const manageUsers = async (canteen) => {
      selectedCanteen.value = canteen;
      await loadUsersForCanteen(canteen);
      showUserModal.value = true;
    };

    // Carregar usuários de uma cantina específica
    const loadUsersForCanteen = async (canteen) => {
      try {
        if (!canteen.activeUsers || canteen.activeUsers.length === 0) {
          selectedCanteenUsers.value = [];
          return;
        }

        // Agora os activeUsers já contêm email e uid
        selectedCanteenUsers.value = canteen.activeUsers.map(user => ({
          uid: user.uid,
          email: user.email
        }));

        console.log('Usuários ativos da cantina:', canteen.name, canteen.activeUsers);
      } catch (error) {
        console.error("Erro ao carregar usuários da cantina:", error);
      }
    };

    // Adicionar usuário à cantina
    const addUserToCanteen = async () => {
      if (!newUserEmail.value.trim() || !newUserUID.value.trim()) {
        alert("Por favor, preencha email e UID do usuário");
        return;
      }

      try {
        const userUID = newUserUID.value.trim();
        const userEmail = newUserEmail.value.trim();

        // Verificar se usuário já está na cantina
        if (selectedCanteen.value.activeUsers && 
            selectedCanteen.value.activeUsers.some(user => user.uid === userUID)) {
          alert("Usuário já está ativo nesta cantina");
          return;
        }

        // Remover usuário de outras cantinas
        const updatePromises = canteens.value
          .filter(canteen => canteen.id !== selectedCanteen.value.id)
          .map(async (canteen) => {
            if (canteen.activeUsers && canteen.activeUsers.some(user => user.uid === userUID)) {
              const updatedActiveUsers = canteen.activeUsers.filter(user => user.uid !== userUID);
              await updateDoc(doc(db, "canteens", canteen.id), { 
                activeUsers: updatedActiveUsers 
              });
            }
          });
        
        await Promise.all(updatePromises);

        // Adicionar usuário à cantina selecionada
        const currentActiveUsers = selectedCanteen.value.activeUsers || [];
        const newActiveUsers = [...currentActiveUsers, { uid: userUID, email: userEmail }];

        await updateDoc(doc(db, "canteens", selectedCanteen.value.id), {
          activeUsers: newActiveUsers,
        });

        // Atualizar dados locais
        selectedCanteen.value.activeUsers = newActiveUsers;
        await loadUsersForCanteen(selectedCanteen.value);
        await loadCanteens();

        newUserEmail.value = '';
        newUserUID.value = '';
        alert("Usuário adicionado com sucesso!");

      } catch (error) {
        console.error("Erro ao adicionar usuário:", error);
        alert("Erro ao adicionar usuário");
      }
    };

    // Remover usuário da cantina
    const removeUserFromCanteen = async (userUID) => {
      if (!confirm("Tem certeza que deseja remover este usuário?")) return;

      try {
        const currentActiveUsers = selectedCanteen.value.activeUsers || [];
        const newActiveUsers = currentActiveUsers.filter(user => user.uid !== userUID);

        await updateDoc(doc(db, "canteens", selectedCanteen.value.id), {
          activeUsers: newActiveUsers,
        });

        selectedCanteen.value.activeUsers = newActiveUsers;
        await loadUsersForCanteen(selectedCanteen.value);
        await loadCanteens();

        alert("Usuário removido com sucesso!");

      } catch (error) {
        console.error("Erro ao remover usuário:", error);
        alert("Erro ao remover usuário");
      }
    };

    // Fechar modal de usuários
    const closeUserModal = () => {
      showUserModal.value = false;
      selectedCanteen.value = null;
      selectedCanteenUsers.value = [];
      newUserEmail.value = '';
      newUserUID.value = '';
    };

    // Abrir modal para adicionar nova cantina
    const openAddModal = () => {
      editingCanteen.value = null;
      canteenForm.value = { name: "", active: false };
      showModal.value = true;
    };

    // Abrir modal para editar cantina existente
    const editCanteen = (canteen) => {
      showModal.value = true;
      editingCanteen.value = canteen;
      canteenForm.value = {
        name: canteen.name,
        active: false,
      };
    };

    // Fechar modal
    const closeModal = () => {
      showModal.value = false;
      editingCanteen.value = null;
      canteenForm.value = { name: "", active: false };
    };

    // Método handleSubmit para admin
    const handleSubmit = async (formData) => {
      try {
        if (!formData.name || !formData.name.trim()) {
          alert("Por favor, digite o nome da cantina");
          return;
        }

        if (editingCanteen.value) {
          // Editar cantina existente
          await updateDoc(doc(db, "canteens", editingCanteen.value.id), {
            name: formData.name.trim(),
          });
        } else {
          // Criar nova cantina
          await addDoc(collection(db, "canteens"), {
            name: formData.name.trim(),
            activeUsers: [],
          });
        }

        closeModal();
        await loadCanteens();
        
      } catch (error) {
        console.error("Erro ao salvar cantina:", error);
        alert("Erro ao salvar cantina");
      }
    };

    const deleteCanteen = async (id) => {
      if (!confirm("Tem certeza que deseja excluir esta cantina?")) return;

      try {
        await deleteDoc(doc(db, "canteens", id));
        await loadCanteens();
        
        if (ExportTarget.value && ExportTarget.value.id === id) {
          ExportTarget.value = null;
          selectedCanteenForChart.value = '';
        }
        
      } catch (error) {
        console.error("Erro ao excluir cantina:", error);
        alert("Erro ao excluir cantina");
      }
    };

    const questionario = async () => {
      try {
        router.push("/");
      } catch (error) {
        console.error("Erro ao adentrar em Questionario:", error);
      }
    };

    const logout = async () => {
      try {
        await signOut(getAuth());
        router.push("/login");
      } catch (error) {
        console.error("Erro ao fazer logout:", error);
      }
    };

    onMounted(async () => {
      initializeAuth();
      await loadCanteens();
      
      if (isAdmin.value) {
        await loadAllUsers();
      }
    });
    
    return {
      canteens,
      ExportTarget,
      loading,
      loadingChart,
      canteenForm,
      editingCanteen,
      currentUser,
      showModal,
      showUserModal,
      selectedCanteen,
      selectedCanteenUsers,
      newUserEmail,
      newUserUID,
      userActiveCanteen,
      selectedCanteenForChart,
      isAdmin,
      formatDate,
      getLastFeedbackDate,
      selectCanteenForChart,
      loadCanteenForChart,
      questionario,
      handleSubmit,
      editCanteen,
      openAddModal,
      closeModal,
      closeUserModal,
      deleteCanteen,
      manageUsers,
      addUserToCanteen,
      removeUserFromCanteen,
      logout,
    };
  },
};
</script>
<style scoped>
.admin {
  font-family: "Segoe UI", sans-serif;
  background-color: #f7f9fc;
  min-height: 100vh;
}

header {
  background-color: #2e4254;
  color: #fff;
  padding: clamp(0.5rem, 2vw, 1rem);
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom-left-radius: min(30px, 5vw);
  border-bottom-right-radius: min(30px, 5vw);
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  height: min(80px, 15vh);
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

.admin-content {
  max-width: 1200px;
  margin: 2rem auto;
  padding: 0 1rem;
}

.card {
  background: white;
  border-radius: 12px;
  padding: clamp(1rem, 3vw, 2rem);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.05);
  margin-bottom: 2rem;
}

.card h2 {
  color: #2e4254;
  font-size: min(1.5rem, 5vw);
  margin-bottom: 1.5rem;
}

button {
  padding: 0.8rem 1.5rem;
  border-radius: 6px;
  border: none;
  font-size: min(1rem, 4vw);
  cursor: pointer;
  transition: all 0.3s;
}

.logout-btn {
  background-color: transparent;
  border: 1px solid white;
  color: white;
}

.logout-btn:hover {
  background-color: rgba(255, 255, 255, 0.1);
}

.canteens-grid {
  display: grid;
  gap: 1rem;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
}

.canteen-item {
  background: #f8f9fa;
  border-radius: 8px;
  padding: 1rem;
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.canteen-item.add-canteen {
  border: 2px dashed #00b894;
  background: #f0fffe;
  align-items: center;
  justify-content: center;
  min-height: 120px;
}

.add-canteen-content {
  text-align: center;
}

.add-canteen-content h3 {
  color: #00b894;
  margin-bottom: 1rem;
}

.add-btn {
  background-color: #00b894;
  color: white;
  border: none;
  padding: 0.8rem 1.5rem;
  border-radius: 6px;
  font-size: 1rem;
  cursor: pointer;
  transition: all 0.3s;
  display: flex;
  align-items: center;
  gap: 0.5rem;
}

.add-btn:hover {
  background-color: #019875;
  transform: translateY(-2px);
}

.add-btn span {
  font-size: 1.2rem;
  font-weight: bold;
}

.canteen-info {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.5rem;
}

.status {
  padding: 0.3rem 0.6rem;
  border-radius: 4px;
  font-size: 0.9rem;
  color: white;
}

.status.active {
  background-color: #00b894;
}

.status:not(.active) {
  background-color: #bdc3c7;
}

.canteen-actions {
  display: flex;
  gap: 0.5rem;
  flex-wrap: wrap;
}

.edit-btn,
.delete-btn,
.manage-btn {
  flex: 1;
  padding: 0.5rem;
  border-radius: 4px;
  font-size: 0.9rem;
  min-width: 80px;
}

.edit-btn {
  background-color: #0984e3;
  color: white;
}
.select-modern {
    display: inline-block;
    width: auto;
    padding: 0.4rem 1.2rem;
    border: 2px solid #e1e8ed;
    border-radius: 8px;
    font-size: 0.875rem;
    color: #2e4254;
    background-color: #fff;
    background-image: url("data:image/svg+xml,%3csvg xmlns='http://www.w3.org/2000/svg' fill='none' viewBox='0 0 20 20'%3e%3cpath stroke='%236b7280' stroke-linecap='round' stroke-linejoin='round' stroke-width='1.5' d='m6 8 4 4 4-4'/%3e%3c/svg%3e");
    background-position: right 0.75rem center;
    background-repeat: no-repeat;
    background-size: 1em 1em;
    appearance: none;
    transition: all 0.2s ease;
    cursor: pointer;
    min-width: 140px; /* opcional, ajusta tamanho mínimo */
}


.edit-btn:hover {
  background-color: #0770c4;
}

.delete-btn {
  background-color: #d63031;
  color: white;
}

.delete-btn:hover {
  background-color: #b92c2c;
}

.manage-btn {
  background-color: #6c5ce7;
  color: white;
}

.manage-btn:hover {
  background-color: #5a4fcf;
}

.loading,
.no-canteens {
  text-align: center;
  padding: 1rem;
  color: #555;
}

/* Estilos para usuários normais */
.canteen-info-card {
  border-left: 4px solid #00b894;
}

.active-canteen-info h3 {
  color: #2e4254;
  margin-bottom: 1rem;
}

.active-canteen-info p {
  margin: 0.5rem 0;
  color: #555;
}

.no-active-canteen {
  border-left: 4px solid #bdc3c7;
  text-align: center;
}

.no-active-canteen p {
  color: #555;
  margin-top: 1rem;
}

/* Modal para gerenciar usuários */
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.modal-content {
  background: white;
  border-radius: 12px;
  padding: 2rem;
  max-width: 500px;
  width: 90%;
  max-height: 80vh;
  overflow-y: auto;
}

.modal-content h2 {
  color: #2e4254;
  margin-bottom: 1.5rem;
}

.user-management {
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

.add-user-section,
.active-users-section {
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  padding: 1rem;
}

.add-user-section h3,
.active-users-section h3 {
  color: #2e4254;
  margin-bottom: 1rem;
}

.user-input {
  width: 100%;
  padding: 0.8rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  margin-bottom: 1rem;
  font-size: 1rem;
}

.add-user-btn {
  background-color: #00b894;
  color: white;
  width: 100%;
}

.add-user-btn:hover {
  background-color: #019875;
}

.users-list {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.user-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.8rem;
  background-color: #f8f9fa;
  border-radius: 4px;
}

.user-info {
  display: flex;
  flex-direction: column;
  gap: 0.2rem;
}

.user-email {
  font-weight: 600;
  color: #2e4254;
}

.user-uid {
  font-size: 0.8rem;
  color: #666;
}

.remove-user-btn {
  background-color: #d63031;
  color: white;
  padding: 0.4rem 0.8rem;
  font-size: 0.8rem;
}

.remove-user-btn:hover {
  background-color: #b92c2c;
}

.no-users {
  text-align: center;
  color: #555;
  padding: 1rem;
}

.modal-actions {
  margin-top: 2rem;
  display: flex;
  justify-content: flex-end;
}

.cancel-btn {
  background-color: #bdc3c7;
  color: white;
}

.cancel-btn:hover {
  background-color: #95a5a6;
}

@media (max-width: 768px) {
  .canteens-grid {
    grid-template-columns: 1fr;
  }
  
  .canteen-actions {
    flex-direction: column;
  }
  
  .canteen-actions button {
    flex: none;
  }
  
  .modal-content {
    padding: 1rem;
    margin: 1rem;
  }
}
</style>