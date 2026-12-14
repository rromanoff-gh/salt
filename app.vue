<template>
  <div class="page-shell">
    <NuxtPage />
    <SiteLogo />
    <button
      type="button"
      class="theme-toggle"
      :class="{ 'theme-toggle--fixed': route.path !== '/' }"
      :aria-label="toggleLabel"
      :title="toggleLabel"
      @click="toggleTheme"
    >
      <svg viewBox="0 0 24 24" width="21" height="21" stroke="currentColor" fill="none" stroke-width="1.6" aria-hidden="true">
        <path v-if="light" d="M20.8 14A9 9 0 0 1 10 3.2 9 9 0 1 0 20.8 14Z" />
        <g v-else>
          <circle cx="12" cy="12" r="4.5" />
          <path d="M12 1v3m0 16v3M1 12h3m16 0h3M4 4l2 2m12 12 2 2M4 20l2-2M18 6l2-2" />
        </g>
      </svg>
    </button>
  </div>
</template>

<script setup lang="ts">
const route = useRoute()
const theme = useCookie<'light' | 'dark'>('salt-theme', {
  default: () => 'light',
  maxAge: 60 * 60 * 24 * 365,
  sameSite: 'lax',
})
const light = computed(() => theme.value !== 'dark')
const toggleLabel = computed(() => light.value ? 'Включить тёмную тему' : 'Включить светлую тему')
provide('lightTheme', light)

function toggleTheme() {
  const nextTheme = light.value ? 'dark' : 'light'
  if (!document.startViewTransition || window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    theme.value = nextTheme
    return
  }

  document.startViewTransition(async () => {
    theme.value = nextTheme
    await nextTick()
    // Дождаться нового кадра вывески до начала плавного перехода.
    const images = document.querySelectorAll<HTMLImageElement>('.hero__image')
    await Promise.allSettled(Array.from(images, image => image.decode()))
  })
}

useHead(() => ({
  htmlAttrs: { 'data-theme': light.value ? 'light' : 'dark' },
  meta: [{ name: 'theme-color', content: light.value ? '#ffffff' : '#090909' }],
}))
</script>

<style scoped>
.theme-toggle {
  position: absolute;
  top: calc(9px + env(safe-area-inset-top));
  right: 8px;
  z-index: 3;
  display: grid;
  place-items: center;
  width: 44px;
  height: 44px;
  color: var(--orange);
}

.theme-toggle--fixed {
  position: fixed;
  z-index: 61;
}

.theme-toggle:hover {
  color: var(--orange-hot);
}
</style>
