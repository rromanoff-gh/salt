import { publicUrl } from '../utils/publicUrl'

export type PostImage = { src: string; alt: string }

type TelegramPost = {
  type: 'video'
  id: string
  src: string
  poster: string
} | {
  type: 'text'
  id: number
  date: string
  images: [PostImage, ...PostImage[]]
  lead: string
  intro?: string
  paragraphs?: (string | { text: string; href: string })[][]
  time?: string
  schedule?: string[]
  entry?: string
}

export const channelUrl = 'https://t.me/solkzn'

const posts: TelegramPost[] = [
  {
    type: 'text',
    id: 12216,
    date: '2026-12-13',
    images: [{
      src: '/images/telegram-shorohi.webp',
      alt: 'Афиша «Шорохи» в Ангаре. Марк Грибоедов & Джерк live, Bilgesez',
    }],
    lead: 'Сегодня собираемся приобретать новый аудиоопыт — в Ангаре Шорохи!',
    paragraphs: [
      [
        'С импровизационным шумовым концертом в ре миноре — Марк Грибоедов и Джерк. Первый — композитор, 1/2 дуэта ',
        { text: 'yung acid', href: 'https://www.instagram.com/_yungacid_?igsh=bnM3dXBhdXhwZGF0' },
        ', куратор лейбла ',
        { text: 'Get Busy', href: 'https://www.instagram.com/getbusyrecordings?igsh=MXE4ZjQxN2d1ZjR2dw==' },
        ', выпускающий музыку и выступающий под неприлично большим количеством имён. Второй — фронтмен самой меланхоличной казанской инди-рок-группы ',
        { text: 'jerk', href: 'https://vk.ru/jerksound' },
        ', любовь к которой мы бережно храним в сердцах.',
      ],
      [
        'Перед ними с сетом — Bilgesez. Прибасованный эмбиент и musique concrète, где искажённые записи академических выступлений и подслушанных разговоров медленно распадаются на звуки абсурда и психоделии.',
      ],
    ],
    time: 'Начало в 21:00',
    entry: 'Свободный вход / 18+',
  },
  {
    type: 'video',
    id: 'video-6517',
    src: '/telegram-6517.mp4',
    poster: '/images/telegram-6517.webp',
  },
  {
    type: 'text',
    id: 12209,
    date: '2026-12-12',
    images: [
      { src: '/images/telegram-indie-1.webp', alt: 'Афиша «Инди слёзы», 12 декабря, 22:00' },
      { src: '/images/telegram-indie-2.webp', alt: 'Reenat — 22:00' },
      { src: '/images/telegram-indie-3.webp', alt: 'Staedsam, hybrid live — 00:00' },
      { src: '/images/telegram-indie-4.webp', alt: 'Tendersol — 02:30' },
      { src: '/images/telegram-indie-5.webp', alt: 'Гонки в подполье: 23:00 XYM, 00:00 tàgi b2b DJ Нормис, 01:30 DJ XNX, 02:30 Nitekid' },
      { src: '/images/telegram-indie-6.webp', alt: 'Timur Ptahin — 00:30' },
    ],
    lead: 'Сегодня льём Инди слёзки!',
    intro: 'Наш поклон в сторону эстетики indie sleaze и форма ностальгии по клубной культуре стыка нулевых и десятых.',
    paragraphs: [
      [
        'Когда вечеринки были экстремально оголтелыми, каждая ночь проживалась «как в последний раз» и музыка была такой же dirty — тонущий в дисторшене инди-рок, электроклэш и нью-рейв.',
      ],
      [
        'В подполье разгоняемся под функциональный клаб мьюзик. В лайнапе сразу три гостя! ',
        { text: 'Dj XNX', href: 'https://www.instagram.com/dj_xnx?igsh=MWhmdnRzdWh1OGE3Zw==' },
        ' — сын лейбла ',
        { text: 'Get Busy', href: 'https://www.instagram.com/getbusyrecordings?igsh=MXFkMjkwbHE5eTh4MA==' },
        ', продюсер незаурядной грубой электроники, выходившей на лейблах по всему миру, искусный ниндзя бутлегов и мэшапов. И сильнейший бэк-ту-бэк: красавчик ',
        { text: 'tàgi', href: 'https://www.instagram.com/____tagi____?bqrl=aGl4d2xodXA5OTUy' },
        ' и ',
        { text: 'undergroover', href: 'https://www.instagram.com/undergroover?fqnt=MThqcDcyMmZvcjRxaQ==' },
        ' под своим альтернативным алиасом.',
      ],
    ],
    schedule: ['Начало наверху в 22:00', 'Внизу в 23:00'],
    entry: 'Вход 500₽ или свободно подписчикам нашего тг-канала\nfc / 18+',
  },
]

export const telegramPosts: TelegramPost[] = posts.map((post) => {
  if (post.type === 'video') {
    return { ...post, src: publicUrl(post.src), poster: publicUrl(post.poster) }
  }
  return {
    ...post,
    images: post.images.map((image) => ({ ...image, src: publicUrl(image.src) })) as typeof post.images,
  }
})
