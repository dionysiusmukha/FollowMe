<script setup>
import { ref } from "vue";
</script>

<template>
  <div class="auth">
    <form action="" method="post" class="auth-form">
      <div class="login-cont">
        <label for="login" class="login-label">Login: </label>
        <input type="text" name="login" id="login" />
      </div>
      <div class="password-cont">
        <label for="password">Password: </label>
        <input type="text" name="password" id="password" />
      </div>
      <div class="button-cont">
        <input type="button" value="Login" id="button" name="button" />
      </div>
    </form>
  </div>
</template>

<style scoped>
.auth-form {
  display: flex;
  flex-direction: column;
  gap: 2rem;
  align-items: center;
}

.login-cont {
  display: flex;
  gap: 5ch;
}

.password-cont {
  display: flex;
  gap: 2ch;
}

.auth {
  display: flex;
  justify-content: center;
  align-items: center;
  margin-top: 10rem;
  margin-bottom: 14rem;
}

#button {
  margin-top: 5rem;
  width: 10rem;
  height: 2rem;
  background-color: #725ac1;
  color: white;
  border-radius: 1rem;
}
</style>
