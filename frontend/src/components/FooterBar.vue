<script setup>
import { ref } from "vue";
const href = ref("https://github.com/dionysiusmukha");
</script>

<template>
  <div class="footer-bar">
    <a :href target="_blank" class="link">Created by Denis</a>
  </div>
</template>

<style scoped>
.footer-bar {
  border-top: 2px #cac4ce5f solid;
  text-align: center;
  padding: 2rem 0 2rem 0;
}
.link {
  text-decoration: none;
  text-decoration: underline;
  color: aqua;
  font-style: italic;
}
</style>
