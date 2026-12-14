import type { Meta, StoryObj } from '@nuxtjs/storybook'
import TelegramSection from './TelegramSection.vue'

const meta = {
  title: 'Соль/Telegram',
  component: TelegramSection,
  tags: ['autodocs'],
} satisfies Meta<typeof TelegramSection>

export default meta
type Story = StoryObj<typeof meta>

export const Channel: Story = {
  name: 'Канал',
}
