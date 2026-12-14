import type { Meta, StoryObj } from '@nuxtjs/storybook'
import SiteLogo from './SiteLogo.vue'

const sections = [
  ['wifi', 'Wi-Fi'],
  ['menu', 'Меню'],
  ['afisha', 'Афиша'],
  ['telegram', 'Telegram'],
  ['rent', 'Аренда'],
  ['team', 'Команда'],
  ['faq', 'FAQ'],
  ['contacts', 'Контакты'],
] as const

const pins = sections
  .map(
    ([id, title]) => `
      <section data-pin="${id}" style="min-height:70vh;padding:24px 16px">
        <h2 style="margin:0;color:var(--orange);font-size:12px;letter-spacing:0.22em;text-transform:uppercase">${title}</h2>
      </section>
    `,
  )
  .join('')

const meta = {
  title: 'Соль/Шапка',
  component: SiteLogo,
  tags: ['autodocs'],
} satisfies Meta<typeof SiteLogo>

export default meta
type Story = StoryObj<typeof meta>

export const Pins: Story = {
  name: 'Пины разделов',
  render: () => ({
    components: { SiteLogo },
    template: `<div style="min-height:200vh"><SiteLogo />${pins}</div>`,
  }),
}
