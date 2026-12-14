<template>
  <section
    v-if="post"
    id="telegram"
    ref="section"
    class="telegram"
    aria-labelledby="telegram-title"
    aria-roledescription="карусель"
    @touchstart.passive="startSwipe"
    @touchend.passive="endSwipe"
  >
    <header class="telegram__head" data-pin="telegram" data-pin-hide="telegram">
      <h2 id="telegram-title">Telegram</h2>
      <span class="telegram__line" aria-hidden="true" />
      <span class="telegram__count">{{ pad(active + 1) }} / {{ pad(telegramPosts.length) }}</span>
      <div v-if="telegramPosts.length > 1" class="telegram__controls">
        <button type="button" aria-label="Предыдущий пост" @click="move(-1)">
          <svg viewBox="0 0 24 16" aria-hidden="true"><path d="M23 8H2m6-6L2 8l6 6" /></svg>
        </button>
        <button type="button" :aria-label="paused ? 'Возобновить смену постов' : 'Приостановить смену постов'" @click="paused = !paused">
          <svg viewBox="0 0 24 16" aria-hidden="true">
            <path v-if="paused" d="M8 2 18 8 8 14Z" />
            <path v-else d="M9 2v12m6-12v12" />
          </svg>
        </button>
        <button type="button" aria-label="Следующий пост" @click="move(1)">
          <svg viewBox="0 0 24 16" aria-hidden="true"><path d="M1 8h21m-6-6 6 6-6 6" /></svg>
        </button>
      </div>
      <a class="telegram__channel" :href="channelUrl" target="_blank" rel="noopener noreferrer" aria-label="Telegram-канал @solkzn">
        <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
          <path d="M21.5 3.6 2.9 11.2c-1.3.5-1.3 1.2-.2 1.5l4.8 1.5 1.8 5.6c.2.7.1 1 .8 1 .5 0 .8-.2 1.1-.6l2.7-2.6 5.1 3.8c.9.5 1.6.2 1.8-.9L22.9 4.9c.3-1.3-.5-1.9-1.4-1.3ZM9.1 13.7l-3.8-1.2 12.9-5.2-10.6 6.4.2.1.5 4.4.1-3.5 2.1-1.9 3.9 2.9-5.3-2Z" />
        </svg>
        <span>@solkzn</span>
      </a>
    </header>

    <article
      :key="post.id"
      class="post"
      :class="{ 'post--album': post.type === 'text' && post.images.length > 1 }"
    >
      <video
        v-if="post.type === 'video'"
        ref="player"
        class="post__video"
        :src="post.src"
        :poster="post.poster"
        controls
        playsinline
        :autoplay="visible"
        muted
        loop
        preload="none"
        aria-label="Видео из Telegram-канала «Соли»"
      >
        <a :href="post.src">Открыть видео</a>
      </video>
      <template v-else>
        <TelegramAlbum v-if="post.images.length > 1" :images="post.images" @viewing="viewing = $event" />
        <a v-else class="post__poster" :href="post.images[0].src" target="_blank" rel="noopener" aria-label="Открыть изображение в полном размере">
          <img :src="post.images[0].src" :alt="post.images[0].alt" loading="lazy" />
        </a>
        <div class="post__preview">
          <time :datetime="post.date">{{ post.date.split('-').reverse().join('.') }}</time>
          <h3>{{ post.lead }}</h3>
          <p v-if="post.intro" class="post__intro">{{ post.intro }}</p>
          <div v-if="post.schedule" class="post__schedule">
            <span v-for="line in post.schedule" :key="line">{{ line }}</span>
          </div>
          <button
            v-if="paragraphs.length"
            class="post__toggle"
            type="button"
            :aria-expanded="expanded"
            :aria-controls="`post-${post.id}`"
            @click="expanded = !expanded"
          >
            {{ expanded ? 'Свернуть' : 'Читать пост' }}
            <svg width="16" height="16" viewBox="0 0 16 16" stroke="currentColor" aria-hidden="true">
              <path d="M0 8h16" />
              <path v-if="!expanded" d="M8 0v16" />
            </svg>
          </button>
        </div>
        <div v-if="paragraphs.length" :id="`post-${post.id}`" class="post__body" :class="{ 'is-open': expanded }">
          <p v-for="(paragraph, i) in paragraphs" :key="i">
            <template v-for="(part, j) in paragraph" :key="j">
              <template v-if="typeof part === 'string'">{{ part }}</template>
              <a v-else :href="part.href" target="_blank" rel="noopener noreferrer">{{ part.text }}</a>
            </template>
          </p>
        </div>
        <footer class="post__footer">
          <span v-if="post.time">{{ post.time }}</span>
          <span v-if="post.entry">{{ post.entry }}</span>
          <a :href="`${channelUrl}/${post.id}`" target="_blank" rel="noopener noreferrer" aria-label="Открыть пост в Telegram">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true">
              <path d="M3 21 20 4M4 4h16v16" />
            </svg>
          </a>
        </footer>
      </template>
    </article>
  </section>
</template>

<script setup lang="ts">
import { channelUrl, telegramPosts } from '~/data/telegramPosts'

const section = ref<HTMLElement>()
const player = ref<HTMLVideoElement>()
const active = ref(0)
const post = computed(() => telegramPosts[active.value])
const paragraphs = computed(() => {
  const item = post.value
  if (item?.type !== 'text') return []
  return item.paragraphs?.filter(p => p.some(part => (typeof part === 'string' ? part : part.text).trim())) ?? []
})
const expanded = ref(false)
const viewing = ref(false)
const paused = ref(false)
const inView = ref(false)
const tabVisible = ref(false)
const visible = computed(() => inView.value && tabVisible.value)
const rotating = computed(() => visible.value && !paused.value && !expanded.value && !viewing.value && telegramPosts.length > 1)

function pad(n: number) {
  return String(n).padStart(2, '0')
}

function move(step: number) {
  if (viewing.value || telegramPosts.length < 2) return
  expanded.value = false
  active.value = (active.value + step + telegramPosts.length) % telegramPosts.length
}

watch([active, rotating], (_, __, cleanup) => {
  if (!rotating.value) return
  const timer = window.setTimeout(() => move(1), 10_000)
  cleanup(() => window.clearTimeout(timer))
})

watchEffect((cleanup) => {
  const video = player.value
  if (!video || !visible.value) return
  // Если браузер запретил автозапуск, остаются штатные элементы управления.
  video.play().catch(() => {})
  cleanup(() => video.pause())
}, { flush: 'post' })

let touch: Touch | undefined

function startSwipe(event: TouchEvent) {
  touch = event.touches.length === 1 && !(event.target as Element).closest('video, dialog')
    ? event.touches[0] : undefined
}

function endSwipe(event: TouchEvent) {
  if (!touch) return
  const dx = event.changedTouches[0].clientX - touch.clientX
  const dy = event.changedTouches[0].clientY - touch.clientY
  touch = undefined
  if (Math.abs(dx) > 44 && Math.abs(dx) > Math.abs(dy)) move(dx < 0 ? 1 : -1)
}

function syncVisibility() {
  tabVisible.value = !document.hidden
}

let observer: IntersectionObserver | undefined
onMounted(() => {
  if (!section.value) return
  syncVisibility()
  document.addEventListener('visibilitychange', syncVisibility)
  observer = new IntersectionObserver(([entry]) => {
    inView.value = entry.isIntersecting
  }, { rootMargin: '-80px 0px -60px', threshold: 0.15 })
  observer.observe(section.value)
})

onBeforeUnmount(() => {
  observer?.disconnect()
  document.removeEventListener('visibilitychange', syncVisibility)
})
</script>

<style scoped>
.telegram {
  max-width: 972px;
  margin: 28px auto 0;
  padding: 0 16px 8px;
}

.telegram__head,
.post__footer,
.telegram__channel,
.post__toggle {
  display: flex;
  align-items: center;
  gap: 12px;
}

.telegram__head {
  margin-bottom: 14px;
  font-size: 12px;
}

.telegram__head h2 {
  margin: 0;
  font-size: inherit;
  letter-spacing: 0.22em;
  text-transform: uppercase;
  color: var(--orange);
}

.telegram__line {
  flex: 1;
  max-width: 20vw;
  height: 1px;
  background: var(--section-rule);
}

.telegram__count {
  color: var(--meta);
  letter-spacing: 0.08em;
  white-space: nowrap;
  font-variant-numeric: tabular-nums;
}

.telegram__controls {
  display: flex;
  margin-block: -11px;
  margin-left: auto;
}

.telegram__controls button {
  display: grid;
  place-items: center;
  width: clamp(30px, 9vw, 42px);
  height: 40px;
  color: var(--orange);
}

.telegram__controls svg {
  width: 21px;
  stroke: currentColor;
  stroke-width: 1.5;
  fill: none;
}

@media (max-width: 439px) {
  .telegram__head {
    gap: 6px;
  }

  .telegram__channel span {
    display: none;
  }
}

.telegram__channel {
  gap: 6px;
  margin-left: auto;
  padding: 8px 0;
  margin-block: -8px;
  font-weight: 600;
}

.post {
  display: grid;
  grid-template-columns: 42% 1fr;
  gap: 14px;
}

@media (prefers-reduced-motion: no-preference) {
  .post {
    animation: post-in 0.32s ease-out;
  }
}

@keyframes post-in {
  from { opacity: 0; transform: translateY(5px); }
}

.post__video {
  grid-area: 1 / 1 / -1 / -1;
  width: 100%;
  aspect-ratio: 16 / 9;
  background: #000;
}

.post__poster {
  align-self: start;
}

.post__poster img {
  width: 100%;
  aspect-ratio: 4 / 5;
  object-fit: contain;
}

.post__preview {
  grid-area: 1 / 2;
  display: flex;
  flex-direction: column;
  padding-top: 2px;
}

.post__preview time {
  color: var(--meta);
  font: 500 11px var(--font-mono);
  letter-spacing: 0.06em;
}

.post__preview h3 {
  margin: 10px 0 0;
  font-size: clamp(14px, 3.9vw, 20px);
  line-height: 1.35;
  letter-spacing: -0.015em;
  text-wrap: balance;
}

.post__intro {
  margin: 10px 0 0;
  font-size: clamp(12px, 3.2vw, 15px);
  line-height: 1.45;
  color: var(--text-secondary);
}

.post__schedule {
  display: grid;
  gap: 4px;
  margin-top: 14px;
  font-size: 12px;
  font-weight: 700;
}

.post__toggle {
  justify-content: space-between;
  min-height: 44px;
  margin: auto 0 -10px;
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.13em;
  color: var(--orange);
}

.post__body {
  display: none;
  grid-column: 1 / -1;
  color: var(--text-secondary);
  font-size: 14px;
  line-height: 1.55;
}

.post__body.is-open {
  display: block;
}

.post__body p {
  margin: 0;
}

.post__body p + p {
  margin-top: 12px;
}

.telegram a {
  color: var(--orange);
}

.telegram a:hover,
.post__toggle:hover {
  color: var(--orange-hot);
}

.post__footer {
  grid-column: 1 / -1;
  flex-wrap: wrap;
  gap: 4px 14px;
  border-top: 1px solid rgba(255, 107, 22, 0.22);
  font-size: clamp(11px, 3.2vw, 13px);
  font-weight: 600;
}

.post__footer a {
  display: flex;
  justify-content: flex-end;
  align-items: center;
  margin-left: auto;
  width: 44px;
  height: 44px;
}

.post--album .post__footer {
  display: grid;
  grid-template-columns: 1fr auto;
  padding-top: 10px;
  white-space: pre-line;
  line-height: 1.6;
}

@media (min-width: 720px) {
  .post {
    grid-template-columns: min(38%, 324px) 1fr;
    grid-template-rows: auto 1fr auto;
    column-gap: clamp(24px, 4vw, 48px);
  }

  .post__poster {
    grid-row: 1 / 4;
  }

  .post--album {
    grid-template-rows: auto auto 1fr auto;
  }

  .post__toggle {
    display: none;
  }

  .post__body {
    display: block;
    font-size: 15px;
  }

  .post__body,
  .post__footer {
    grid-column: 2;
  }

  .post__footer {
    grid-row: -2;
  }
}
</style>
