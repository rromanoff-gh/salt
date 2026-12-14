import type { Meta, StoryObj } from '@nuxtjs/storybook'
import MenuPage from '../pages/menu.vue'

const meta = {
  title: 'Соль/Меню',
  component: MenuPage,
  tags: ['autodocs'],
} satisfies Meta<typeof MenuPage>

export default meta
type Story = StoryObj<typeof meta>

export const Restaurant: Story = {
  name: 'Ресторан',
}
