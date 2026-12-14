import type { Meta, StoryObj } from '@nuxtjs/storybook'
import HeroSection from './HeroSection.vue'

const meta = {
  title: 'Соль/Герой',
  component: HeroSection,
  tags: ['autodocs'],
} satisfies Meta<typeof HeroSection>

export default meta
type Story = StoryObj<typeof meta>

export const Evening: Story = {
  name: 'Обложка',
}
