<template>
    <div class="cantina-registro">
      <h2>Cadastro da Cantina</h2>
      <form @submit.prevent="registerCanteen">
        <div>
          <label for="name">Nome da Cantina:</label>
          <input type="text" id="name" v-model="canteen.name" required>
        </div>
        <div>
          <label for="location">Localização:</label>
          <input type="text" id="location" v-model="canteen.location" required>
        </div>
        <div>
          <label for="description">Descrição:</label>
          <textarea id="description" v-model="canteen.description"></textarea>
        </div>
        <button type="submit">Cadastrar</button>
      </form>
    </div>
  </template>
  
  <script>
  import { db } from "@/services/firebase";
  
  export default {
    name: "CanteenRegistration",
    data() {
      return {
        canteen: {
          name: "",
          location: "",
          description: ""
        }
      };
    },
    methods: {
      async registerCanteen() {
        try {
          await db.collection("canteens").add({
            ...this.canteen,
            createdAt: new Date()
          });
          alert("Cantina cadastrada com sucesso!");
          this.canteen = { name: "", location: "", description: "" };
        } catch (error) {
          console.error("Erro ao cadastrar cantina:", error);
        }
      }
    }
  };
  </script>
  
  <style scoped>
  .canteen-registration form {
    display: flex;
    flex-direction: column;
  }
  .canteen-registration form div {
    margin-bottom: 1rem;
  }
  </style>