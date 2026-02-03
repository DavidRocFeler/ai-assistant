<script setup lang="ts">
import ChatHeader from './ChatHeader.vue'
import ChatMessages from './ChatMessages.vue'
import ChatInput from './ChatInput.vue'
import { useChat } from '../../composables/useChat'

const {
  messages,
  newMessage,
  isLoading,
  chatMessages,
  sendMessage
} = useChat()

// Eliminamos el handleSend y usamos directamente sendMessage
// Ya que la lógica de añadir el mensaje estará solo en useChat

const handleClose = () => {
  console.log('Cerrar chat')
}
</script>

<template>
  <div class="chat-container">
    <ChatHeader @close="handleClose" />
    
    <ChatMessages 
      ref="chatMessages"
      :messages="messages" 
    />
    
    <ChatInput
      v-model="newMessage"
      :is-loading="isLoading"
      @send="sendMessage"
    />
  </div>
</template>

<style scoped>
.chat-container {
  width: 100%;
  position: relative;
  margin-left: auto;
  padding-top: 4rem;
  box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
}

@media (min-width: 500px) {
  .chat-container {
    width: 75%;
  }
}
</style>