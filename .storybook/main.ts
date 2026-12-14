import type { StorybookConfig } from '@nuxtjs/storybook'
import { rm } from 'node:fs/promises'
import { join } from 'node:path'

// Изолируем генерируемые модули Nuxt от параллельно запущенного сайта.
process.env.SALT_STORYBOOK = '1'

const config: StorybookConfig = {
  core: {
    disableTelemetry: true,
  },
  stories: [
    process.env.SALT_STORYBOOK_DRAFTS === '1'
      ? '../components/**/*.stories.ts'
      : '../components/**/!(ConceptMenu|MenuIdeaCarousel|SiteLogo).stories.ts',
  ],
  addons: ['@storybook/addon-docs'],
  framework: {
    name: '@storybook-vue/nuxt',
    options: {},
  },
  staticDirs: ['../public'],
  async viteFinal(vite, { configType, outputDir }) {
    if (configType === 'DEVELOPMENT') {
      // Адаптер загружает production-конфиг Nuxt даже для storybook dev.
      // Vue нужен dev runtime, а WebSocket уже обслуживается самим Storybook.
      vite.mode = 'development'
      vite.define = { ...vite.define, 'process.env.NODE_ENV': JSON.stringify('development') }
      vite.plugins = vite.plugins?.filter(
        plugin => !plugin || !('name' in plugin) || plugin.name !== 'nuxt:dev-server',
      )
    }
    if (configType === 'PRODUCTION' && outputDir) {
      // Адаптер Nuxt сохраняет конфиги с локальными путями в публичный каталог.
      for (const name of ['nuxt', 'storybook', 'final']) {
        await rm(join(outputDir, 'logs', `vite-${name}.config.json`), { force: true })
      }
    }
    return vite
  },
}

export default config
