import type { Meta, StoryObj } from '@nuxtjs/storybook'
import RentPage from '../pages/rent.vue'

const meta = {
  title: 'Соль/Аренда',
  component: RentPage,
  tags: ['autodocs'],
} satisfies Meta<typeof RentPage>

export default meta
type Story = StoryObj<typeof meta>

export const Venues: Story = {
  name: 'Площадки',
}
