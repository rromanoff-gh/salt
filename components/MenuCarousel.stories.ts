import type { Meta, StoryObj } from '@nuxtjs/storybook'
import MenuCarousel from './MenuCarousel.vue'
import { menuSlides, rentalSlides } from '../stories/fixtures'

const meta = {
  title: 'Соль/Карусель',
  component: MenuCarousel,
  tags: ['autodocs'],
  decorators: [
    (story) => ({
      components: { story },
      template: '<div style="max-width:972px;margin-inline:auto;display:flow-root"><story /></div>',
    }),
  ],
  args: {
    slides: menuSlides,
    // Отрицательный отступ нужен только поверх обложки главной.
    overlap: false,
  },
  argTypes: {
    overlap: { control: false },
    slides: { control: false },
  },
} satisfies Meta<typeof MenuCarousel>

export default meta
type Story = StoryObj<typeof meta>

export const Menu: Story = {
  name: 'Меню',
}

export const Rental: Story = {
  name: 'Аренда',
  args: {
    slides: rentalSlides,
    pin: 'rent',
    label: 'Аренда',
    caption: 'Аренда',
  },
}
