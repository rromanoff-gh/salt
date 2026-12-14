import type { Meta, StoryObj } from '@nuxtjs/storybook'
import TelegramAlbum from './TelegramAlbum.vue'
import { telegramPosts } from '../data/telegramPosts'

const album = telegramPosts.find((post) => post.type === 'text' && post.images.length > 1)

if (!album || album.type !== 'text') {
  throw new Error('В данных Telegram нет поста-альбома')
}

const meta = {
  title: 'Соль/Альбом Telegram',
  component: TelegramAlbum,
  tags: ['autodocs'],
  args: {
    images: album.images,
  },
} satisfies Meta<typeof TelegramAlbum>

export default meta
type Story = StoryObj<typeof meta>

export const Gallery: Story = {
  name: 'Галерея',
}
