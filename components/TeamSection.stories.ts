import type { Meta, StoryObj } from '@nuxtjs/storybook'
import TeamSection from './TeamSection.vue'

const meta = {
  title: 'Соль/Команда',
  component: TeamSection,
  tags: ['autodocs'],
} satisfies Meta<typeof TeamSection>

export default meta
type Story = StoryObj<typeof meta>

export const Vacancies: Story = {
  name: 'Карточка вакансий',
}
