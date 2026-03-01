<script setup>
import Layout from "./components/layouts/Layout.vue";
import Feed from "./components/pages/Feed.vue";
import Auth from "./components/pages/Auth.vue";
import Profile from "./components/pages/Profile.vue";

const shownScreen = 3;
</script>

<template>
  <Layout>
    <Feed v-if="shownScreen == 1" />
    <Auth v-if="shownScreen == 2" />
    <Profile v-if="shownScreen == 3" />
  </Layout>
</template>

<style scoped></style>
