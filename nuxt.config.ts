export default defineNuxtConfig({
  buildDir: process.env.SALT_STORYBOOK === '1' ? '.nuxt-storybook' : '.nuxt',
  compatibilityDate: '2025-12-13',
  devtools: { enabled: false },
  nitro: {
    preset: process.env.NITRO_PRESET || 'node-server',
    compressPublicAssets: process.env.NITRO_PRESET !== 'github-pages',
  },
  vite: {
    define: {
      __SALT_BASE__: JSON.stringify(process.env.NUXT_APP_BASE_URL || '/'),
    },
  },
  css: ['~/assets/css/main.css'],
  app: {
    baseURL: process.env.NUXT_APP_BASE_URL || '/',
    head: {
      title: 'СОЛЬ — ресторан и афиша',
      htmlAttrs: { lang: 'ru' },
      meta: [
        { name: 'viewport', content: 'width=device-width, initial-scale=1, viewport-fit=cover' },
        { name: 'description', content: 'Ресторан Соль — меню, афиша и билеты' },
      ],
      link: [
        { rel: 'preconnect', href: 'https://fonts.googleapis.com' },
        { rel: 'preconnect', href: 'https://fonts.gstatic.com', crossorigin: '' },
        {
          rel: 'stylesheet',
          href: 'https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600&family=Manrope:wght@500;600;700;800&display=swap',
        },
      ],
    },
  },
})
