<script setup>
import { ref } from "vue";
import { users } from "../../mock/mockData.js";
</script>

<template>
  <div class="posts">
    <div class="test-users">
      <p v-for="item in users" class="user">{{ item.nickname }}</p>
    </div>
    <p>
      Lorem ipsum dolor sit amet consectetur adipisicing elit. Voluptates totam
      esse quis nisi nesciunt recusandae, explicabo in commodi vero ea
      asperiores dicta incidunt magni, consequatur quae aliquam cum velit ex.
      Aliquid consequuntur officiis quidem quas minus veritatis suscipit
      reprehenderit perferendis labore, molestiae natus illo laudantium aut et
      sunt in illum deserunt incidunt ab expedita similique. Obcaecati numquam
      natus tempora accusantium. Sapiente porro laudantium commodi inventore
      dolorum perferendis temporibus adipisci beatae dolorem quidem tempora
      quia, maxime tempore dicta repellat voluptatum nemo cupiditate, optio, cum
      alias. Consequuntur, quibusdam doloremque. Porro, eveniet rem! Labore
      provident, iure corporis eveniet dolorem, exercitationem eligendi rem cum
      possimus assumenda, corrupti doloribus molestiae facilis distinctio
      obcaecati quibusdam itaque laboriosam illo veniam! Aut, quas iusto minima
      voluptates unde alias! Totam facilis dolor atque animi distinctio cumque
      esse autem non ut nihil in voluptas natus, sed sequi, eum modi quis sint
      obcaecati assumenda! Excepturi voluptates odit ea itaque! Quod, cum?
      Facilis iste asperiores sunt ratione excepturi incidunt eius maiores, in
      odit laboriosam necessitatibus ad expedita autem eligendi soluta deserunt
      rerum distinctio tempore fugit aut aliquid itaque corporis quis? Sunt,
      illum? Recusandae et totam pariatur nihil harum provident minus blanditiis
      illum, molestiae doloribus, hic sequi odio vero iusto voluptatibus
      dignissimos earum quaerat. Quis hic a quo accusantium dolor quibusdam
      ratione suscipit! Eaque enim est eveniet cumque neque itaque fugiat
      molestiae temporibus debitis modi quo, facere illum odit numquam
      molestias. Iusto nam recusandae eveniet accusantium? Corporis dolores
      suscipit quos aliquam, sequi temporibus? Eos, quibusdam tempora, deleniti
      temporibus ab voluptatum nihil unde, facere debitis architecto nesciunt!
      Doloremque, ipsam id, porro sequi ea eaque beatae dignissimos temporibus
      nam exercitationem placeat architecto officia voluptatum nisi. Possimus
      soluta consectetur magnam provident nemo accusantium quisquam. Quos libero
      voluptate rerum, itaque accusamus quisquam dolor repudiandae obcaecati
      nisi, quia laudantium esse nesciunt deleniti est voluptas quasi cumque
      quibusdam deserunt.
    </p>
  </div>
</template>

<style scoped>
.posts {
  display: flex;
  flex-direction: column;
  max-width: 800px;
  margin: 0 auto;
  gap: 2rem;
}
</style>
