import type { Meta, StoryObj } from '@nuxtjs/storybook'
import EventsSection from './EventsSection.vue'
import { events } from '../stories/fixtures'

const meta = {
  title: 'Соль/Афиша',
  component: EventsSection,
  tags: ['autodocs'],
} satisfies Meta<typeof EventsSection>

export default meta
type Story = StoryObj<typeof meta>

export const List: Story = {
  name: 'Список',
  args: { events },
}

export const Single: Story = {
  name: 'Одно событие',
  args: { events: events.slice(0, 1) },
}
