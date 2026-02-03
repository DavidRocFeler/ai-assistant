<script setup lang="ts">
defineProps<{
  disabled?: boolean
}>()
</script>

<template>
  <button 
    class="button"
    :disabled="disabled"
  >
    <slot></slot>
  </button>
</template>

<style scoped>
.button {
  padding: 1.25rem 1rem 1.25rem 1rem;
  border-radius: 0 9999px 9999px 0;
  position: absolute;
  right: 0;
  background-color: var(--lokai-blue);
  color: white;
  cursor: pointer;
  font-weight: 500;
  transition: all 0.2s;
  outline: none;
  border: none; /* Añadir esto */
  -webkit-appearance: none; /* Añadir esto */
  -moz-appearance: none; /* Añadir esto */
  appearance: none; /* Añadir esto */
}

.button:focus {
  outline: none;
  box-shadow: none; /* Añadir esto */
}

.button:active {
  outline: none;
  border: none; /* Añadir esto */
}

.button:disabled {
  opacity: 0.5;
}
</style>