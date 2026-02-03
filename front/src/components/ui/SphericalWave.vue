<script setup lang="ts">
// No necesitamos nada en el script para este componente
</script>

<template>
  <div class="spherical-wave-container">
    <!-- Contenedor exterior que contiene todas las ondas -->
    <div class="wave-wrapper">
      <!-- Efectos de onda exterior -->
      <div class="outer-wave"></div>
      <div class="middle-wave"></div>
      <div class="gradient-wave"></div>
      
      <!-- Círculo interior (cielo blanco) -->
      <div class="inner-circle"></div>
    </div>
  </div>
</template>

<style scoped>
.spherical-wave-container {
  display: flex;
  align-items: center;
  justify-content: center;
}

.wave-wrapper {
  position: relative;
  width: 1.25rem;
  height: 1.25rem;
}

.outer-wave {
  position: absolute;
  inset: 0;
  border-radius: 9999px;
  background: linear-gradient(to right, #D1CDBD, #AAB3BC, #D1CDBD);
  filter: blur(4px);
  animation: pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite;
}

.middle-wave {
  position: absolute;
  inset: 0;
  border-radius: 9999px;
  background-color: var(--lokai-blue);
}

.gradient-wave {
  position: absolute;
  inset: 0;
  border-radius: 9999px;
  background: linear-gradient(to right, #AAB3BC, #D5CDD4, #AAB3BC);
  opacity: 0.25;
}

.inner-circle {
  position: absolute;
  inset: 0;
  margin: auto;
  width: 0.6rem;
  height: 0.6rem;
  border-radius: 9999px;
  background-color: white;
  animation: latido 2s ease-in-out infinite;
}

@keyframes pulse {
  0%, 100% {
    opacity: 1;
  }
  50% {
    opacity: .8;
  }
}

@keyframes latido {
  0%, 100% {
    transform: scale(1);
    opacity: 1;
  }
  50% {
    transform: scale(0.95);
    opacity: 0.8;
  }
}
</style>