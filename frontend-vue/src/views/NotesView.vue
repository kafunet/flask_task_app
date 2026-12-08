<script setup lang="ts">
import NotesApp from '@/components/NotesApp.vue';

</script>
<template>
  <div class="about">
    <h1>Notaki goes here</h1>
    <NotesApp></NotesApp>
  </div>
</template>

<style>
@media (min-width: 1024px) {
  .about {
    min-height: 100vh;
    display: flex;
    align-items: center;
  }
}
</style>
