<script setup lang="ts">
import type { Message } from '../../types/chat'
import MessageBubble from './MessageBubble.vue'

defineProps<{
  messages: Message[]
}>()
</script>

<template>
  <div class="chat-messages">
    <MessageBubble 
      v-for="(message, index) in messages" 
      :key="index"
      :message="message"
    />
  </div>
</template>

<style scoped>
.chat-messages {
  padding: 1rem;
  max-height: calc(100vh - 180px);
  overflow-y: auto;
  background-color: white;
}

/* Para un scrollbar más elegante */
.chat-messages::-webkit-scrollbar {
  width: 6px;
}

.chat-messages::-webkit-scrollbar-track {
  background: #f1f1f1;
}

.chat-messages::-webkit-scrollbar-thumb {
  background: #888;
  border-radius: 3px;
}

.chat-messages::-webkit-scrollbar-thumb:hover {
  background: #555;
}
</style>