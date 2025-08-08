<template>
  <teleport to="body">
    <div v-if="visible" class="modal-overlay" @click="closeOnOverlay">
      <div class="modal-content" @click.stop>
        <h2 class="modal-title">
          {{ editingCanteen ? 'Editar Cantina' : 'Nova Cantina' }}
        </h2>
        <form @submit.prevent="handleSubmit" class="modal-form">
          <div class="form-group">
            <label for="canteen-name" class="form-label">
              Nome da Cantina:
            </label>
            <input
              type="text"
              id="canteen-name"
              v-model="localForm.name"
              required
              placeholder="Digite o nome da cantina"
              class="form-input"
            />
          </div>
          <div class="form-group">
            <label class="checkbox-label">
              <input
                type="checkbox"
                v-model="localForm.active"
                class="checkbox-input"
              />
              <span class="checkbox-text">Definir como cantina ativa para avaliação</span>
            </label>
          </div>
          <div class="form-actions">
            <button
              type="submit"
              class="btn btn-primary"
            >
              {{ editingCanteen ? 'Atualizar' : 'Cadastrar' }}
            </button>
            <button
              type="button"
              @click="close"
              class="btn btn-secondary"
            >
              Cancelar
            </button>
          </div>
        </form>
      </div>
    </div>
  </teleport>
</template>

<script>
export default {
  name: 'editCanteen',
  props: {
    visible: {
      type: Boolean,
      default: false
    },
    editingCanteen: {
      type: Object,
      default: null
    },
    canteenForm: {
      type: Object,
      required: true
    }
  },
  emits: ['close', 'submit'],
  data() {
    return {
      localForm: {
        name: '',
        active: false
      }
    }
  },
  watch: {
    canteenForm: {
      handler(newVal) {
        if (newVal) {
          this.localForm = { 
            name: newVal.name || '',
            active: newVal.active || false
          };
        }
      },
      deep: true,
      immediate: true
    },
    visible(newVal) {
      if (newVal) {
        // Garantir que o formulário seja atualizado quando o modal abrir
        this.localForm = {
          name: this.canteenForm?.name || '',
          active: this.canteenForm?.active || false
        };
      }
    }
  },
  methods: {
    close() {
      this.$emit('close');
    },
    closeOnOverlay(event) {
      if (event.target === event.currentTarget) {
        this.close();
      }
    },
    handleSubmit() {
      // Validar se o nome não está vazio
      if (!this.localForm.name.trim()) {
        alert('Por favor, digite o nome da cantina');
        return;
      }
      
      this.$emit('submit', {
        name: this.localForm.name.trim(),
        active: this.localForm.active
      });
    }
  }
}
</script>

<style scoped>
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.5);
  backdrop-filter: blur(4px);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 9999;
  animation: fadeIn 0.2s ease-out;
}

.modal-content {
  background: white;
  padding: 2rem;
  border-radius: 12px;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
  width: 90%;
  max-width: 500px;
  max-height: 90vh;
  overflow-y: auto;
  animation: slideIn 0.2s ease-out;
}

.modal-title {
  font-size: 1.5rem;
  font-weight: bold;
  margin-bottom: 1.5rem;
  color: #2e4254;
  text-align: center;
}

.modal-form {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.form-label {
  font-size: 0.9rem;
  font-weight: 500;
  color: #374151;
}

.form-input {
  padding: 0.75rem;
  border: 2px solid #e5e7eb;
  border-radius: 8px;
  font-size: 1rem;
  transition: all 0.2s;
}

.form-input:focus {
  outline: none;
  border-color: #3b82f6;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1);
}

.checkbox-label {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  cursor: pointer;
  padding: 0.5rem 0;
}

.checkbox-input {
  width: 1.2rem;
  height: 1.2rem;
  accent-color: #3b82f6;
}

.checkbox-text {
  font-size: 0.9rem;
  color: #374151;
}

.form-actions {
  display: flex;
  gap: 1rem;
  margin-top: 1rem;
}

.btn {
  flex: 1;
  padding: 0.75rem 1.5rem;
  border: none;
  border-radius: 8px;
  font-size: 1rem;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s;
}

.btn-primary {
  background-color: #10b981;
  color: white;
}

.btn-primary:hover {
  background-color: #059669;
  transform: translateY(-1px);
}

.btn-secondary {
  background-color: #6b7280;
  color: white;
}

.btn-secondary:hover {
  background-color: #4b5563;
  transform: translateY(-1px);
}

@keyframes fadeIn {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}

@keyframes slideIn {
  from {
    transform: translateY(-30px) scale(0.95);
    opacity: 0;
  }
  to {
    transform: translateY(0) scale(1);
    opacity: 1;
  }
}

/* Responsividade */
@media (max-width: 640px) {
  .modal-content {
    width: 95%;
    padding: 1.5rem;
  }
  
  .form-actions {
    flex-direction: column;
  }
  
  .btn {
    width: 100%;
  }
}
</style>