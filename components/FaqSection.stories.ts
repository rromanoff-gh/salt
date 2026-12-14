import type { Meta, StoryObj } from '@nuxtjs/storybook'
import FaqSection from './FaqSection.vue'
import { faq } from '../stories/fixtures'

const meta = {
  title: 'Соль/FAQ',
  component: FaqSection,
  tags: ['autodocs'],
  args: {
    items: faq,
  },
} satisfies Meta<typeof FaqSection>

export default meta
type Story = StoryObj<typeof meta>

export const Full: Story = {
  name: 'Все вопросы',
}

export const Teaser: Story = {
  name: 'Тизер со ссылкой',
  args: { more: true },
}

export const Search: Story = {
  name: 'С поиском',
  args: { searchable: true },
}
