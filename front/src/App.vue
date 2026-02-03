<script setup lang="ts">
import ChatContainer from './components/chat/ChatContainer.vue'
</script>

<template>
  <div class="app-wrapper">
    <ChatContainer />
  </div>
</template>

<style>
.app-wrapper {
  min-height: 100vh;
  display: flex;
  background-color: white;
}
</style>