import type { Meta, StoryObj } from '@nuxtjs/storybook'
import VacanciesPage from '../pages/vacancies.vue'

const meta = {
  title: 'Соль/Вакансии',
  component: VacanciesPage,
} satisfies Meta<typeof VacanciesPage>

export default meta

export const Positions: StoryObj<typeof meta> = {
  name: 'Открытые позиции',
}
