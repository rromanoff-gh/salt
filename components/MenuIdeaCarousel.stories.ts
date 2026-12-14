import type { Meta, StoryObj } from '@nuxtjs/storybook'
import MenuIdeaCarousel from './MenuIdeaCarousel.vue'
import { menuSlides } from '../stories/fixtures'

const names = ['Кино', 'Афиша', 'Полароид', 'Сплит', 'Билет', 'Центр', 'Метка', 'Вертикаль', 'Стекло'] as const

const meta = {
  title: 'Соль/Идеи меню',
  component: MenuIdeaCarousel,
  tags: ['autodocs'],
  args: {
    slides: menuSlides,
    variant: 1,
  },
} satisfies Meta<typeof MenuIdeaCarousel>

export default meta
type Story = StoryObj<typeof meta>

export const Film: Story = { name: names[0], args: { variant: 1 } }
export const Poster: Story = { name: names[1], args: { variant: 2 } }
export const Polaroid: Story = { name: names[2], args: { variant: 3 } }
export const Split: Story = { name: names[3], args: { variant: 4 } }
export const Ticket: Story = { name: names[4], args: { variant: 5 } }
export const Center: Story = { name: names[5], args: { variant: 6 } }
export const Mark: Story = { name: names[6], args: { variant: 7 } }
export const Vertical: Story = { name: names[7], args: { variant: 8 } }
export const Glass: Story = { name: names[8], args: { variant: 9 } }
