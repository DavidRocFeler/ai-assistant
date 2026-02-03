<script setup lang="ts">
import Button from '../ui/Button.vue'

defineProps<{
  modelValue: string
  isLoading: boolean
}>()

const emit = defineEmits<{
  (e: 'update:modelValue', value: string): void
  (e: 'send'): void
}>()

const handleKeydown = (event: KeyboardEvent) => {
  // Si es Shift + Enter, permite nueva línea
  if (event.key === 'Enter' && event.shiftKey) {
    return
  }
  // Si es solo Enter, envía el mensaje
  if (event.key === 'Enter') {
    event.preventDefault()
    emit('send')
  }
}
</script>

<template>
  <div class="chat-input-container">
    <div class="input-wrapper">
      <textarea
        :value="modelValue"
        @input="$emit('update:modelValue', ($event.target as HTMLTextAreaElement).value)"
        @keydown="handleKeydown"
        @send="$emit('send')"
        placeholder="Type your message..."
        class="message-input"
        :disabled="isLoading"
        rows="1"
      />
      <Button 
        @click="$emit('send')" 
        class="send-button"
        :disabled="isLoading"
      >
        <span>{{ isLoading ? 'Send' : 'Send' }}</span>
      </Button>
    </div>
  </div>
</template>

<style scoped>
.chat-input-container {
  background-color: white;
  position: fixed;
  bottom: 0;
  padding: 1rem 0.75rem;
  width: 100%;
  border-top: 1px solid #f3f4f6;
  backdrop-filter: blur(12px);
}

.input-wrapper {
  position: relative;
  width: 93%;
  display: flex;
  align-items: flex-end;
  gap: 0.5rem;
}

.message-input {
  width: 99%;
  padding: 0.5rem 1rem;
  border-radius: 9999px;
  border: 1px solid #e5e7eb;
  background-color: white;
  font-size: 0.875rem;
  resize: none;
  min-height: 1rem;
  max-height: 5rem;
  overflow-y: auto;
  line-height: 1.5;
}

.message-input:focus {
  outline: none;
  box-shadow: 0 0 0 2px var(--lokai-blue);
}

.send-button {
  min-width: 60px;
  height: 36px;
  display: flex;
  align-items: center;
  justify-content: center;
}

@media (min-width: 500px) {
  .chat-input-container {
    width: 75%;
  }
}
</style>