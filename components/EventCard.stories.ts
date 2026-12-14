import type { Meta, StoryObj } from '@nuxtjs/storybook'
import EventCard from './EventCard.vue'
import { events } from '../stories/fixtures'

const meta = {
  title: 'Соль/Карточка события',
  component: EventCard,
  tags: ['autodocs'],
} satisfies Meta<typeof EventCard>

export default meta
type Story = StoryObj<typeof meta>

export const NewYear: Story = {
  name: 'Новогодняя ночь',
  args: { event: events[0] },
}

export const Concert: Story = {
  name: 'Концерт',
  args: { event: events[1] },
}
