import type { Meta, StoryObj } from '@nuxtjs/storybook'
import HomePage from '../pages/index.vue'
import SiteLogo from './SiteLogo.vue'

const meta = {
  title: 'Соль/Главная',
  component: HomePage,
} satisfies Meta<typeof HomePage>

export default meta

export const Overview: StoryObj<typeof meta> = {
  name: 'Обзор',
  render: () => ({
    components: { HomePage, SiteLogo },
    template: '<div class="page-shell"><HomePage /><SiteLogo /></div>',
  }),
}
