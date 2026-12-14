<template>
  <main class="rent">
    <header class="cover">
      <div class="cover__frame">
        <img :src="cover" alt="" width="1024" height="576" fetchpriority="high" />
        <div class="cover__copy">
          <span class="label">Аренда</span>
          <h1>Площадки</h1>
        </div>
      </div>
      <a class="cover__link" href="https://t.me/solkzn" target="_blank" rel="noopener noreferrer">
        Написать в Telegram
        <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">
          <path d="M3 21 20 4M4 4h16v16" />
        </svg>
      </a>
      <p>Две площадки. Дату и условия согласуем в Telegram.</p>
    </header>

    <div class="spaces">
      <section v-for="space in spaces" :id="space.id" :key="space.id">
        <h2 class="label">
          {{ space.title }}
          <span class="rule" aria-hidden="true" />
          <span class="meta">{{ space.meta }}</span>
        </h2>
        <img :src="space.image" alt="" />
        <p>{{ space.note }}</p>
      </section>
    </div>
  </main>
</template>

<script setup lang="ts">
import { publicUrl } from '~/utils/publicUrl'

useHead({ title: 'Аренда — СОЛЬ' })

const cover = publicUrl('/images/hero/hero-1024.jpg')

const spaces = [
  {
    id: 'shtabik',
    title: 'Штабик',
    meta: 'VIP',
    image: publicUrl('/images/rent-shtabik.jpg'),
    note: 'Отдельная комната со своей стойкой.',
  },
  {
    id: 'sol',
    title: 'Соль',
    meta: 'Зал',
    image: publicUrl('/images/hero-club.jpg'),
    note: 'Основной зал.',
  },
]
</script>

<style scoped>
.rent {
  --top: calc(62px + env(safe-area-inset-top));
  margin: auto;
  max-width: 760px;
  padding: calc(var(--top) + 8px) 16px 40px;
}

h1, h2, p { margin: 0; }

.cover__frame {
  position: relative;
  height: clamp(198px, 57vw, 320px);
  clip-path: polygon(0 40px, calc(100% - 40px) 0, 100% 0, 100% 100%, 0 100%);
  background: #191512;
}

.cover__frame img,
.spaces img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.cover__frame img { object-position: center 34%; }

.cover__copy {
  position: absolute;
  inset: 0;
  display: flex;
  flex-direction: column;
  justify-content: flex-end;
  align-items: flex-start;
  gap: 5px;
  padding: 18px;
  background: linear-gradient(0deg, #090705df, transparent 58%);
  color: var(--on-photo);
}

.label {
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: .22em;
  text-transform: uppercase;
  color: var(--orange);
}

.cover__copy .label { color: var(--orange); font-size: 10px; }
h1 { font-size: clamp(23px, 6vw, 30px); font-weight: 800; line-height: 1.15; letter-spacing: -.03em; }

.cover__link {
  display: flex;
  justify-content: space-between;
  align-items: center;
  min-height: 44px;
  gap: 8px;
  font-size: 13px;
  font-weight: 700;
}

.cover__link svg, .cover__link:hover { color: var(--orange); }
.cover p { font-size: 11px; line-height: 1.5; color: var(--meta); margin: -4px 0 12px; }

.spaces { padding-top: 12px; }
section { scroll-margin-top: calc(var(--top) + 16px); }
section + section { margin-top: 36px; }

.rule { flex: 1; height: 1px; background: var(--section-rule); }
.meta { color: var(--meta); font: 400 11px var(--font-mono); letter-spacing: .08em; }

.spaces img {
  display: block;
  height: clamp(160px, 46vw, 240px);
  margin-top: 14px;
  object-position: center;
  background: #191512;
}

section p {
  margin-top: 12px;
  font-size: 15px;
  line-height: 1.45;
  font-weight: 600;
}

@media (min-width: 940px) {
  .rent {
    max-width: 960px;
    padding-inline: 32px;
  }

  .cover__frame { height: clamp(260px, 42svh, 420px); }
  .spaces img { height: 280px; }
}
</style>
