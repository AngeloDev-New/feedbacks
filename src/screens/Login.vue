<template>
  <div class="login-page">
    <header>
      <div class="start">
        <img src="@/assets/logobpk.png" alt="Logo">
      </div>
      <h1>ÁREA ADMINISTRATIVA</h1>
      <div class="back-button">
        <button @click="$router.push('/')">Voltar</button>
      </div>
    </header>
    <LoginForm />
  </div>
</template>

<script>
import LoginForm from '@/components/LoginForm.vue'

export default {
  name: 'LoginScreen',
  components: {
    LoginForm
  }
}
</script>

<style scoped>
.login-page {
  font-family: "Segoe UI", sans-serif;
  background-color: #f7f9fc;
  margin: 0;
  padding: 0;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

header {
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

.back-button {
  flex: 0 0 auto;
  margin-right: 15px;
}

.back-button button {
  background-color: transparent;
  border: 1px solid white;
  color: white;
  padding: 8px 16px;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.3s;
}

.back-button button:hover {
  background-color: white;
  color: #2E4254;
}
</style>
  margin: 0;
  padding: 0;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

header {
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

.back-button {
  flex: 0 0 auto;
  margin-right: 15px;
}

.back-button button {
  background-color: transparent;
  border: 1px solid white;
  color: white;
  padding: 8px 16px;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.3s;
}

.back-button button:hover {
  background-color: white;
  color: #2E4254;
}
&lt;/style&gt;
