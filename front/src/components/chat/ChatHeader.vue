<script setup lang="ts">
import SphericalWave from '../ui/SphericalWave.vue'

const emit = defineEmits<{
  (e: 'close'): void
}>()

const handleClose = () => {
  emit('close')
}
</script>

<template>
  <div class="chat-header">
    <SphericalWave />
    <span class="agent-name">Grodevai Assistant</span>
    <button class="close-button" @click="handleClose">
      <X />
    </button>
  </div>
</template>

<style scoped>
.chat-header {
  padding: 1rem;
  gap: 1rem;
  background-color: rgb(59, 59, 58);
  color: white;
  display: flex;
  align-items: center;
  position: fixed;
  top: 0;
  width: 100%;
  z-index: 3333;
}

.agent-name {
  font-weight: 500;
}

.close-button {
  margin-left: auto;
  background: none;
  border: none;
  color: white;
  cursor: pointer;
}

@media (min-width: 500px) {
  .chat-header {
    width: 75%;
  }
}
</style>