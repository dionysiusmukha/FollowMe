<script setup>
import { ref } from "vue";
import { users } from "../../mock/mockData.js";
import { posts } from "../../mock/mockData.js";
</script>

<template>
  <div class="posts">
    <div class="post" v-for="(post, postIdx) in posts" :key="postIdx">
      <img v-bind:src="user.avatar" alt="" class="avatar" />
      <p class="nickname">{{ user.nickname }}</p>
    </div>
  </div>
</template>

<style scoped>
.posts {
  display: flex;
  flex-direction: column;
  max-width: 800px;
  margin: 0 auto;
  gap: 10rem;
  padding: 2rem 0;
}

.sub-post {
  display: flex;
  gap: 1rem;
}
.avatar {
  width: 40px;
  height: 40px;
}
.nickname {
  align-self: center;
}
</style>
