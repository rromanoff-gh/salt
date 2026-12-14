import type { Meta, StoryObj } from '@nuxtjs/storybook'
import StackHead from './StackHead.vue'

const meta = {
  title: 'Соль/Заголовок секции',
  component: StackHead,
  tags: ['autodocs'],
  args: {
    title: 'Меню',
    index: 0,
    line: true,
  },
} satisfies Meta<typeof StackHead>

export default meta
type Story = StoryObj<typeof meta>

export const Title: Story = {
  name: 'Заголовок',
}

export const WithMeta: Story = {
  name: 'С мета и подписью',
  args: {
    title: 'Афиша',
    index: 1,
    meta: '03',
    sub: 'TicketsCloud',
  },
}

export const WithAside: Story = {
  name: 'Со слотом справа',
  args: {
    title: 'FAQ',
    index: 2,
    meta: '03',
  },
  render: (args) => ({
    components: { StackHead },
    setup: () => ({ args }),
    template: `
      <StackHead v-bind="args">
        <template #aside>
          <span style="color:#ff6b16;font-size:12px;letter-spacing:0.12em;text-transform:uppercase">ещё</span>
        </template>
      </StackHead>
    `,
  }),
}
