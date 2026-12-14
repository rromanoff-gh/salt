import type { Meta, StoryObj } from '@nuxtjs/storybook'
import ConceptMenu from './ConceptMenu.vue'
import { menuSlides } from '../stories/fixtures'

const meta = {
  title: 'Соль/Концепт меню',
  component: ConceptMenu,
  tags: ['autodocs'],
  args: {
    slides: menuSlides,
  },
} satisfies Meta<typeof ConceptMenu>

export default meta
type Story = StoryObj<typeof meta>

export const Default: Story = {
  name: 'Площадки',
}
