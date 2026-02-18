<script setup>
import { ref } from "vue";
import HeaderBar from "../HeaderBar.vue";
import FooterBar from "../FooterBar.vue";
</script>

<template>
  <header>
    <HeaderBar />
  </header>
  <main><slot /></main>
  <footer>
    <FooterBar />
  </footer>
</template>

<style scoped></style>
