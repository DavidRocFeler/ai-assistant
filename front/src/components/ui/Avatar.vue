<script setup lang="ts">
defineProps<{
  type: 'bot' | 'user'
  initials?: string
}>()
</script>

<template>
  <div :class="['avatar', `${type}-avatar`]">
    <SphericalWave v-if="type === 'bot'" />
    <span v-else class="avatar-initials">{{ initials }}</span>
  </div>
</template>

<style scoped>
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
  background-color: rgba(0, 114, 206, 0.1);
}

.user-avatar {
  background-color: #e5e7eb;
}

.avatar-initials {
  font-size: 0.75rem;
  font-weight: 500;
}
</style>