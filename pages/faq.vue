<template>
  <main class="faq-page">
    <FaqSection :items="faq" searchable />
  </main>
</template>

<script setup lang="ts">
const { faq } = useSiteData()

useHead({ title: 'FAQ — СОЛЬ' })
</script>

<style scoped>
.faq-page {
  min-height: 100dvh;
  padding-top: calc(80px + env(safe-area-inset-top));
}
</style>
