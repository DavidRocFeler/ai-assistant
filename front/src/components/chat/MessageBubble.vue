<script setup lang="ts">
import type { Message } from '../../types/chat'
import SphericalWave from '../ui/SphericalWave.vue'

defineProps<{
  message: Message
}>()
</script>

<template>
  <div :class="['message', `${message.type}-message`]">
    <div v-if="message.type === 'bot'" class="avatar bot-avatar">
      <SphericalWave />
    </div>
    <div :class="['message-content', `${message.type}-content`]">
      <p class="message-text">{{ message.content }}</p>
    </div>
    <div v-if="message.type === 'user'" class="avatar user-avatar">
      <span class="avatar-initials">RD</span>
    </div>
  </div>
</template>

<style scoped>
.message {
  display: flex;
  margin-bottom: 2rem;
  gap: 1rem;
  animation: fadeIn 0.3s ease-in-out;
}

.bot-message {
  justify-content: flex-start;
}

.user-message {
  justify-content: flex-end;
}

.avatar {
  width: 2rem;
  height: 2rem;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.bot-avatar {
  margin-top: 6px;
  background: transparent;
  width: 2rem;
  height: 2rem;
  display: flex;
  align-items: center;
  justify-content: center;
}

.user-avatar {
  background-color: #e5e7eb;
  margin-top: 6px;
}

.avatar-initials {
  font-size: 0.75rem;
  font-weight: 500;
  color: #4b5563;
}

.message-content {
  max-width: 60%;
  padding: 0.75rem;
  border-radius: 13px 13px 13px 0;
  font-size: 0.875rem;
  line-height: 1.5;
}

.message-text {
  white-space: pre-wrap;
  margin: 0;
}

.bot-content {
  background-color: #f3f4f6;
  color: #1f2937;
}

.user-content {
  max-width: 60%;
  padding: 0.75rem;
  border-radius: 13px 13px 0 13px;
  font-size: 0.875rem;
  line-height: 1.5;
  background-color: #f3f4f6;
  color: #1f2937;
}

@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(10px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>