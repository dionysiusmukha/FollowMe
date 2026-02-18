<script setup>
import Layout from "./components/layouts/Layout.vue";
import Feed from "./components/pages/Feed.vue";
import Post from "./components/Post.vue";

const shownScreen = 1;
</script>

<template>
  <Layout>
    <Feed v-if="shownScreen == 1" />
    <Post v-if="shownScreen == 2" />
  </Layout>
</template>

<style scoped></style>
