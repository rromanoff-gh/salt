import type { Preview } from '@nuxtjs/storybook'
import { GLOBALS_UPDATED, SELECT_STORY } from 'storybook/internal/core-events'
import { addons } from 'storybook/preview-api'
import { computed, onBeforeUnmount, provide, ref } from 'vue'

function themeOf(value: unknown) {
  return value === 'dark' ? 'dark' : 'light'
}

// Внутренние ссылки должны менять историю, а не загружать сайт внутри Canvas.
const pages: Record<string, string> = {
  '/': 'соль-главная--overview',
  '/menu': 'соль-меню--restaurant',
  '/rent': 'соль-аренда--venues',
  '/vacancies': 'соль-вакансии--positions',
  '/faq': 'соль-faq--search',
}

function openPage(event: MouseEvent) {
  const link = event.target instanceof Element ? event.target.closest('a[href^="/"]') : null
  if (!(link instanceof HTMLAnchorElement) || link.origin !== location.origin) return
  const storyId = pages[link.pathname]
  if (!storyId) return
  event.preventDefault()
  event.stopPropagation()
  if (window.parent !== window) {
    addons.getChannel().emit(SELECT_STORY, { storyId })
  } else {
    const url = new URL(location.href)
    url.searchParams.set('id', storyId)
    url.hash = link.hash
    location.assign(url)
  }
}

const preview: Preview = {
  initialGlobals: {
    theme: 'light',
  },
  globalTypes: {
    theme: {
      description: 'Тема сайта',
      toolbar: {
        title: 'Тема',
        icon: 'paintbrush',
        items: [
          { value: 'light', icon: 'sun', title: 'Светлая' },
          { value: 'dark', icon: 'moon', title: 'Тёмная' },
        ],
        dynamicTitle: true,
      },
    },
  },
  parameters: {
    layout: 'fullscreen',
    options: {
      storySort: {
        order: ['Соль', ['Главная', 'Меню', 'Аренда', 'Вакансии', 'Карусель', 'Герой', 'Афиша', 'Карточка события', 'Telegram', 'Альбом Telegram', 'Команда', 'FAQ', 'Заголовок секции']],
      },
    },
    controls: {
      matchers: {
        color: /(background|color)$/i,
        date: /Date$/i,
      },
    },
  },
  decorators: [
    (story, context) => ({
      components: { story },
      setup() {
        const theme = ref(themeOf(context.globals.theme))
        const apply = (next: 'light' | 'dark') => {
          theme.value = next
          document.documentElement.dataset.theme = next
        }
        apply(theme.value)

        const channel = addons.getChannel()
        const onGlobals = (payload: { globals?: { theme?: string } }) => {
          apply(themeOf(payload.globals?.theme))
        }
        channel.on(GLOBALS_UPDATED, onGlobals)
        onBeforeUnmount(() => channel.off(GLOBALS_UPDATED, onGlobals))

        provide('lightTheme', computed(() => theme.value === 'light'))
        return {
          openPage,
          surface: {
            background: context.viewMode === 'docs' ? 'var(--bg)' : 'transparent',
            color: 'var(--text)',
            minHeight: context.viewMode === 'docs' ? 'auto' : '100vh',
            display: 'flow-root',
            overflowX: 'clip',
          },
        }
      },
      template: '<div :style="surface" @click.capture="openPage"><story /></div>',
    }),
  ],
}

export default preview
