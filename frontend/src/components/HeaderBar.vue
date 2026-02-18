<script setup>
import { ref, onMounted, onUnmounted } from "vue";

const actionWithAvatar = ref("click");
const listItems = ref([
  {
    label: "Profile",
    url: "https://fastapi.tiangolo.com/tutorial/sql-databases/#create-models",
  },
  {
    label: "Settings",
    url: "https://fastapi.tiangolo.com/tutorial/sql-databases/#create-models",
  },
  {
    label: "Help",
    url: "https://vuejs.org/guide/essentials/template-syntax.html",
  },
  {
    label: "Logout",
    url: "https://fastapi.tiangolo.com/tutorial/sql-databases/#create-models",
  },
]);
const countOfP = 4;
const showMenu = ref(false);
const menuRef = ref(null);
const avaRef = ref(null);

function handleClickOutside(event) {
  if (avaRef.value && avaRef.value.contains(event.target)) {
    return;
  }
  if (menuRef.value && !menuRef.value.contains(event.target)) {
    showMenu.value = false;
  }
}

onMounted(() => {
  document.addEventListener("click", handleClickOutside);
});
onUnmounted(() => {
  document.removeEventListener("click", handleClickOutside);
});
</script>

<template>
  <div class="headerBar">
    <h1>FollowMe</h1>
    <div class="headerSearch">
      <input class="headerSearchInput" type="text" />
    </div>
    <div class="headerProfile">
      <i
        class="fa-regular fa-user"
        v-on:[actionWithAvatar]="showMenu = !showMenu"
        ref="avaRef"
      ></i>
      <div v-if="showMenu" class="drop-list" ref="menuRef">
        <a
          v-for="item in listItems"
          :key="item.label"
          class="profile-drop-list"
          style="display: block"
          :href="item.url"
        >
          {{ item.label }}
        </a>
      </div>
    </div>
  </div>
</template>

<style scoped>
.headerBar {
  display: flex;
  justify-content: space-between;
  padding: 1rem 3rem;
  align-items: center;
  border-bottom: 2px #cac4ce5f solid;
}

.fa-user {
  font-size: 1.5rem;
  cursor: pointer;
}

.headerSearchInput {
  background-color: #cac4ce;
  border-radius: 2rem;
  padding: 0.2rem 0.5rem;
}

h1:hover {
  cursor: pointer;
}

.headerSearchInput:focus {
  outline: none;
}

.drop-list {
  position: absolute;
  width: 5rem;
  text-align: center;
  background-color: #cac4ce;
  margin-left: -1.6rem;
  border: 3px #725ac1 solid;
  border-radius: 5px;
}
</style>
