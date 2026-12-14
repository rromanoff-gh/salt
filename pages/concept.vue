<script setup lang="ts">
import type { MenuSlide } from '~/composables/useSiteData'
import { publicUrl } from '~/utils/publicUrl'

useHead({
  title: 'Соль — бар в Казани · Меню и афиша',
  meta: [{ name: 'robots', content: 'noindex' }],
  link: [{
    rel: 'stylesheet',
    href: 'https://fonts.googleapis.com/css2?family=Unbounded:wght@500;600;700&display=swap',
  }],
})

const { menuSlides, events } = useSiteData()
const heroWebp = [640, 900, 1024].map((width) => `${publicUrl(`/images/hero/hero-${width}.webp`)} ${width}w`).join(', ')
const heroJpeg = publicUrl('/images/hero/hero-1024.jpg')
const clubStyle = { '--club-photo': `url("${publicUrl('/images/hero/hero-900.webp')}")` }
const phone = 'tel:+78432586282'
const map = 'https://yandex.ru/maps/43/kazan/search/Казань%2C%20Профсоюзная%2C%2022/'
const telegram = 'https://t.me/solkzn'
const dialog = ref<HTMLDialogElement>()
const venue = ref<MenuSlide>()
const months = ['янв', 'фев', 'мар', 'апр', 'май', 'июн', 'июл', 'авг', 'сен', 'окт', 'ноя', 'дек']

function showInfo(slide?: MenuSlide) {
  venue.value = slide
  dialog.value?.showModal()
}
</script>

<template>
  <main id="top" class="concept">
    <header class="club" :style="clubStyle">
      <picture>
        <source
          type="image/webp"
          :srcset="heroWebp"
          sizes="(max-width: 720px) 145vw, 100vw"
        />
        <img :src="heroJpeg" alt="" fetchpriority="high" />
      </picture>
      <div class="club__top wrap">
        <a :href="map" target="_blank" rel="noopener">
          <svg viewBox="0 0 24 24" aria-hidden="true">
            <path d="M20 10c0 5.6-8 12-8 12S4 15.6 4 10a8 8 0 1 1 16 0Z" />
            <circle cx="12" cy="10" r="2.8" />
          </svg>
          Профсоюзная, 22
        </a>
        <button type="button" aria-haspopup="dialog" @click="showInfo()">
          <svg viewBox="0 0 24 24" aria-hidden="true">
            <path d="M2 8a16 16 0 0 1 20 0M5.5 12a10.5 10.5 0 0 1 13 0M9 16a5 5 0 0 1 6 0M12 20h.01" />
          </svg>
          Wi-Fi
        </button>
      </div>
      <h1><span>Соль</span>Бар в Казани <i /> с 2014</h1>
      <a class="book" :href="phone" aria-label="Забронировать стол по телефону">
        Забронировать стол
        <svg viewBox="0 0 24 24" aria-hidden="true">
          <path d="M5 19 19 5M5.5 5H19v13.5" />
        </svg>
      </a>
    </header>

    <ConceptMenu :slides="menuSlides" @select="showInfo" />

    <section id="afisha" class="agenda wrap" aria-labelledby="agenda-title">
      <div class="section-heading">
        <h2 id="agenda-title">Афиша</h2>
        <a class="out" :href="telegram" target="_blank" rel="noopener">
          Все события
          <svg viewBox="0 0 24 24" aria-hidden="true">
            <path d="M5 19 19 5M5.5 5H19v13.5" />
          </svg>
        </a>
      </div>
      <a
        v-for="event in events"
        :key="event.id"
        class="gig"
        :href="event.href"
        target="_blank"
        rel="noopener"
      >
        <time class="gig__date" :datetime="event.date.split('.').reverse().join('-')">
          <strong>{{ event.date.slice(0, 2) }}</strong>
          {{ months[Number(event.date.slice(3, 5)) - 1] }}
        </time>
        <div>
          <h3>{{ event.title }}</h3>
          <p>{{ event.time }} <i /> {{ event.price }}</p>
        </div>
        <svg viewBox="0 0 24 24" aria-label="Билеты на TicketsCloud" role="img">
          <g transform="rotate(-30 12 12)">
            <path d="M2 6h20v4a2 2 0 0 0 0 4v4H2v-4a2 2 0 0 0 0-4Z" />
            <path d="M15.5 6v12" stroke-dasharray="2 3" />
          </g>
        </svg>
      </a>
    </section>

    <footer id="contacts" class="wrap">
      <h2>Контакты</h2>
      <a :href="map" target="_blank" rel="noopener">Казань, Профсоюзная, 22 ↗</a>
      <a :href="phone">+7 (843) 258-62-82</a>
      <div>
        <a class="out" :href="telegram" target="_blank" rel="noopener">Telegram ↗</a>
        <a class="out" href="https://www.instagram.com/solkzn/" target="_blank" rel="noopener">Instagram ↗</a>
      </div>
    </footer>

    <dialog ref="dialog" aria-labelledby="info-title" @click.self="dialog?.close()">
      <div class="info">
        <button type="button" aria-label="Закрыть" @click="dialog?.close()">×</button>
        <img v-if="venue" :src="venue.image" alt="" />
        <h2 id="info-title">{{ venue?.title ?? 'Wi-Fi' }}</h2>
        <template v-if="venue">
          <p>Уточнить меню и забронировать стол можно по телефону.</p>
          <a class="out" :href="phone">+7 (843) 258-62-82 ↗</a>
        </template>
        <p v-else>Спросите у бармена, как подключиться к гостевой сети.</p>
      </div>
    </dialog>
  </main>
</template>

<style scoped>
.concept {
  --accent: var(--orange);
  --display: 'Unbounded', var(--font-sans);
  --gutter: clamp(18px, 5vw, 48px);
  --hairline: 1px solid #fff2;
  color: #fff8f1;
  padding-bottom: env(safe-area-inset-bottom);
}

.concept :deep(.wrap) {
  width: min(100% - 2 * var(--gutter), 1080px);
  margin-inline: auto;
}

.concept :deep(svg) {
  width: 18px;
  height: 18px;
  fill: none;
  stroke: currentColor;
  stroke-width: 1.8;
  stroke-linecap: round;
  stroke-linejoin: round;
}

.concept :deep(.section-heading) {
  display: flex;
  align-items: center;
  justify-content: space-between;
  min-height: 44px;
  margin-bottom: 12px;
}

.concept :deep(h2) {
  margin: 0;
  font: 600 clamp(23px, 5.6vw, 30px)/1.2 var(--display);
  letter-spacing: -0.045em;
}

.concept :deep(section), footer {
  scroll-margin-top: 18px;
}

.concept :deep(:focus-visible) {
  outline: 2px solid var(--accent);
  outline-offset: 3px;
}

.club {
  position: relative;
  isolation: isolate;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: space-between;
  height: clamp(354px, 47svh, 114vw);
  overflow: hidden;
  padding: calc(12px + env(safe-area-inset-top)) 0 30px;
  background: #090909;
}

.club picture, .club::after {
  position: absolute;
  inset: 0;
  z-index: -1;
}

.club picture img {
  position: absolute;
  left: 50%;
  top: 31%;
  width: clamp(104%, 145vw, 75svh);
  min-width: 495px;
  max-width: none;
  transform: translate(-48.7%, -26%);
}

.club::after {
  content: '';
  background: linear-gradient(#0906059e, transparent 26%, transparent 60%, #09090966 78%, #090909 100%);
}

.club__top, .club__top > *, .book, .out, h1, .gig p {
  display: flex;
  align-items: center;
  gap: 8px;
}

.club__top {
  justify-content: space-between;
  font-size: 13px;
  font-weight: 700;
}

.club__top a {
  min-height: 44px;
  text-shadow: 0 1px 6px #000;
}

.club__top a svg {
  color: var(--accent);
}

.club__top button {
  padding: 10px 14px;
  background: #0b08066b;
  border: 1px solid #ffffff50;
  border-radius: 99px;
  backdrop-filter: blur(10px);
}

h1 {
  position: absolute;
  top: calc(31% + clamp(35px, 10vw, 94px));
  margin: 0;
  font: 500 10px/1.4 var(--font-mono);
  letter-spacing: .18em;
  text-transform: uppercase;
  text-shadow: 0 1px 6px #000;
}

h1 span {
  position: absolute;
  clip-path: inset(50%);
}

i {
  width: 4px;
  height: 4px;
  border-radius: 50%;
  background: var(--accent);
}

.book {
  gap: 18px;
  padding: 0 22px;
  min-height: 46px;
  background: var(--orange);
  border-radius: 99px;
  color: #1a0c04;
  font-size: 14px;
  font-weight: 800;
  box-shadow: 0 5px 30px rgba(255, 107, 22, 0.14);
  transition: background .2s;
}

.book:hover {
  background: var(--orange);
}

.agenda, footer {
  padding-top: clamp(26px, 6vw, 54px);
}

.out {
  color: var(--accent);
  font-size: 13px;
  font-weight: 700;
  min-height: 44px;
  gap: 5px;
}

.out svg {
  width: 16px;
}

.gig {
  display: grid;
  grid-template-columns: auto 1fr auto;
  gap: clamp(14px, 4vw, 32px);
  align-items: center;
  padding: 18px 4px 18px 0;
  border-top: var(--hairline);
}

.gig:last-child {
  border-bottom: var(--hairline);
}

.gig__date {
  display: grid;
  gap: 4px;
  width: 44px;
  text-align: center;
  font: 500 11px/1 var(--font-mono);
  text-transform: uppercase;
  letter-spacing: .12em;
  color: var(--accent);
}

.gig__date strong {
  letter-spacing: -.04em;
  font: 600 24px/1 var(--display);
}

.gig h3 {
  font-size: clamp(15px, 3.8vw, 21px);
  letter-spacing: -.02em;
  margin: 0;
}

.gig p {
  font: 400 12px/1.3 var(--font-mono);
  color: #bbb6b0;
  margin: 6px 0 0;
}

.gig svg {
  width: 24px;
  height: 24px;
  stroke-width: 1.5;
  color: var(--accent);
}

.gig:hover, footer a:hover, .club__top > :hover {
  color: var(--accent);
}

footer {
  display: grid;
  justify-items: start;
  font-weight: 600;
  padding-bottom: 28px;
}

footer h2 {
  margin-bottom: 14px;
}

footer > a {
  padding: 9px 0;
}

footer div {
  display: flex;
  gap: 24px;
}

dialog {
  width: min(400px, 90vw);
  padding: 0;
  border: var(--hairline);
  color: inherit;
  background: #151311;
  border-radius: 16px;
}

dialog::backdrop {
  background: #000b;
  backdrop-filter: blur(6px);
}

.info {
  padding: 26px;
}

.info button {
  position: absolute;
  top: 10px;
  right: 10px;
  width: 44px;
  height: 44px;
  font-size: 26px;
  border-radius: 50%;
  background: #111d;
}

.info img {
  max-width: none;
  width: calc(100% + 52px);
  height: 200px;
  object-fit: cover;
  margin: -26px -26px 24px;
}

.info p {
  color: #c6c0b9;
  line-height: 1.5;
  margin-bottom: 0;
}

@media (width < 720px) and (height < 720px) {
  .club {
    height: max(312px, 49svh);
    padding-bottom: 20px;
  }

  .club picture img {
    min-width: 440px;
  }
}

@media (min-width: 720px) {
  .club {
    --size: clamp(500px, 61svh, 740px);
    height: var(--size);
    padding-block: 24px 40px;
  }

  .club::before {
    content: '';
    position: absolute;
    inset: -40px;
    background: var(--club-photo) center 30% / cover;
    filter: blur(36px) brightness(.42);
    z-index: -2;
  }

  .club picture img {
    width: calc(var(--size) * 1.53);
    mask-image: linear-gradient(to right, transparent, black 22%, black 78%, transparent);
  }

  h1 {
    top: 41.5%;
    font-size: 12px;
  }

  .book {
    min-height: 50px;
    padding-inline: 26px;
    font-size: 15px;
  }

  .gig {
    padding-block: 26px;
  }

  .gig div {
    display: flex;
    justify-content: space-between;
    align-items: center;
  }

  .gig p {
    margin: 0;
    font-size: 14px;
  }
}

@media (min-width: 840px) {
  .concept :deep(section), footer {
    scroll-margin-top: 86px;
  }
}
</style>
