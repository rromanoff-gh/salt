import { publicUrl } from '../utils/publicUrl'

export type MenuSlide = {
  id: string
  kicker: string
  title: string
  image: string
  href: string
  layout?: 'image-led' | 'split' | 'minimal' | 'typography'
}

export type FaqItem = {
  id: string
  question: string
  answer: string
}

export type Vacancy = {
  id: string
  role: string
  note: string
}

export type EventItem = {
  id: string
  title: string
  date: string
  time: string
  price: string
  image: string
  href: string
}

export function useSiteData() {
  const menuSlides: MenuSlide[] = [
    {
      id: 'restaurant',
      kicker: 'МЕНЮ',
      title: 'Ресторан Соль',
      image: publicUrl('/images/menu-restaurant.jpg?v=wall'),
      href: '/menu',
      layout: 'image-led',
    },
    {
      id: 'yard',
      kicker: 'МЕНЮ',
      title: 'Двор',
      image: publicUrl('/images/menu-yard.jpg'),
      href: '#menu-yard',
      layout: 'split',
    },
    {
      id: 'marat',
      kicker: 'МЕНЮ',
      title: 'Бар Марат',
      image: publicUrl('/images/menu-marat.jpg'),
      href: '#menu-marat',
      layout: 'minimal',
    },
  ]

  const events: EventItem[] = [
    {
      id: 'nye',
      title: 'Новогодняя ночь в «Соли»',
      date: '31.12.2026',
      time: '21:00',
      price: 'от 600 ₽',
      image: publicUrl('/images/event-nye.jpg'),
      href: 'https://ticketscloud.ru',
    },
    {
      id: 'familia',
      title: 'Большой концерт The Familia',
      date: '04.01.2027',
      time: '21:00',
      price: 'от 700 ₽',
      image: publicUrl('/images/event-familia.jpg'),
      href: 'https://ticketscloud.ru',
    },
    {
      id: 'antoha',
      title: 'Антоха МС в Казани',
      date: '22.05.2027',
      time: '19:00',
      price: '1 490 ₽',
      image: publicUrl('/images/event-antoha.jpg'),
      href: 'https://ticketscloud.ru',
    },
  ]

  const rentalSlides: MenuSlide[] = [
    {
      id: 'shtabik',
      kicker: 'АРЕНДА',
      title: 'Штабик\nVIP-комната',
      image: publicUrl('/images/rent-shtabik.jpg'),
      href: '/rent#shtabik',
    },
    {
      id: 'sol-hall',
      kicker: 'АРЕНДА',
      title: 'Соль',
      image: publicUrl('/images/hero-club.jpg'),
      href: '/rent#sol',
    },
  ]

  const vacancies: Vacancy[] = [
    { id: 'bar', role: 'Бармен', note: 'Вечерняя смена за стойкой. Помогать гостям выбрать напитки, смешивать коктейли и поддерживать порядок в баре.' },
    { id: 'hall', role: 'Официант', note: 'Вечерние и ночные смены в зале. Рассказывать о меню, принимать заказы и подавать блюда и напитки.' },
    { id: 'host', role: 'Хостес', note: 'Встречать гостей у входа, помогать с выбором столика и провожать в зал.' },
  ]

  const faq: FaqItem[] = [
    {
      id: 'face',
      question: 'Как пройти фейс-контроль',
      answer: '18+. Обычный вход 500 ₽, подписчикам Telegram — 300 ₽. Репост афиши считают, если он сделан до дня события: на входе смотрят архив сторис. Быстрее зайти через двор, в Бар Марат.',
    },
    {
      id: 'bring',
      question: 'Что можно проносить в заведение',
      answer: 'Свои напитки и еду не проносят. Небольшую сумку можно — её смотрят на входе. Съёмка со штативом и вспышкой только по договорённости.',
    },
    {
      id: 'share',
      question: 'Как отдыхать, не мешая отдыхать другим',
      answer: 'Танцпол и разговоры живут рядом. Если просят пройти или сделать тише — это и есть правило. У сцены и вдоль стойки не встаём стеной.',
    },
  ]

  return { menuSlides, rentalSlides, events, vacancies, faq }
}
