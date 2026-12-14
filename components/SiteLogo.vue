<template>
  <div ref="bar" class="top-bar" :class="{ 'is-on': barOn, 'has-logo': shown }">
    <NuxtLink v-show="shown" to="/" class="site-logo" :style="logoMask" aria-label="На главную" />
    <NuxtLink v-if="back" :to="back.to" class="section-back" :aria-label="back.label">
      <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">
        <path d="M21 12H3m9-9-9 9 9 9" />
      </svg>
    </NuxtLink>
    <TransitionGroup v-else name="pin-top" tag="div" class="pins pins--top">
      <button
        v-for="item in top"
        :key="item.id"
        type="button"
        class="pins__item"
        :style="{ paddingLeft: item.left + 'px' }"
        @click="go(item.id)"
      >
        {{ item.title }}
      </button>
    </TransitionGroup>
  </div>
  <TransitionGroup v-if="!back" name="pin-bottom" tag="div" class="pins pins--bottom" :class="{ 'is-on': bottom.length > 0 }">
    <button
      v-for="item in bottom"
      :key="item.id"
      type="button"
      class="pins__item"
      :style="{ paddingLeft: item.left + 'px' }"
      @click="go(item.id)"
    >
      {{ item.title }}
    </button>
  </TransitionGroup>
</template>

<script setup lang="ts">
import { publicUrl } from '~/utils/publicUrl'

const logoMask = { '--logo-mask': `url("${publicUrl('/images/logo-mark.svg')}")` }

const ROW = 24
const LOGO_H = 30
const LOGO_PAD = 16

const sections = [
  { id: 'wifi', title: 'Wi-Fi' },
  { id: 'menu', title: 'Меню' },
  { id: 'afisha', title: 'Афиша' },
  { id: 'telegram', title: 'Telegram' },
  { id: 'rent', title: 'Аренда' },
  { id: 'team', title: 'Команда' },
  { id: 'faq', title: 'FAQ' },
  { id: 'contacts', title: 'Контакты' },
]

type PinItem = { id: string; title: string; left: number }

const route = useRoute()
const onHome = computed(() => route.path === '/')
const back = computed(() => {
  if (route.name === 'vacancies') return { to: '/#team', label: 'Назад к разделу «Команда»' }
  if (route.name === 'menu') return { to: '/#menu', label: 'Назад к выбору площадки' }
  if (route.name === 'rent') return { to: '/#rent', label: 'Назад к разделу «Аренда»' }
})
const scrolled = ref(false)
const shown = computed(() => !onHome.value || scrolled.value)
const top = ref<PinItem[]>([])
const bottom = ref<PinItem[]>([])
const bar = ref<HTMLElement | null>(null)
const barOn = computed(() => shown.value || top.value.length > 0)

function safeTop() {
  if (!bar.value) return 0
  return parseFloat(getComputedStyle(bar.value).getPropertyValue('--safe')) || 0
}

function barBottom(ids: string[]) {
  if (!shown.value && ids.length === 0) return 0
  const safe = shown.value ? safeTop() : 0
  const padTop = shown.value ? LOGO_PAD + safe : 10
  const padBottom = shown.value ? LOGO_PAD : 10
  const content = Math.max(shown.value ? LOGO_H : 0, ids.length * ROW)
  return padTop + content + padBottom
}

function sourceLeft(id: string) {
  if (id === 'wifi') return 16
  const el = document.querySelector(`[data-pin="${id}"]`)
  if (!el) return 16
  const heading = el.querySelector('h2')
  const left = (heading ?? el).getBoundingClientRect().left
  if (!heading && left < 8) return 16
  return Math.max(0, Math.round(left))
}

let raf = 0

function clearPins() {
  top.value = []
  bottom.value = []
  document.querySelectorAll<HTMLElement>('.is-pin-hidden').forEach((el) => {
    el.classList.remove('is-pin-hidden')
  })
}

function measure() {
  raf = 0
  if (window.matchMedia('(min-width: 940px)').matches) {
    clearPins()
    return
  }
  if (back.value) return
  const viewBottom = window.innerHeight
  const nodes = sections.flatMap((item) => {
    const el = document.querySelector(`[data-pin="${item.id}"]`)
    return el ? [{ ...item, top: el.getBoundingClientRect().top }] : []
  })

  const topIds: string[] = []
  for (const node of nodes) {
    if (node.top <= barBottom(topIds)) topIds.push(node.id)
  }
  const topSet = new Set(topIds)

  const bottomIds: string[] = []
  for (const node of nodes) {
    if (topSet.has(node.id)) continue
    if (node.top >= viewBottom) bottomIds.push(node.id)
  }

  const toPin = ({ id, title }: { id: string; title: string }): PinItem => ({
    id,
    title,
    left: sourceLeft(id),
  })
  top.value = nodes.filter((node) => topSet.has(node.id)).map(toPin)
  bottom.value = nodes.filter((node) => bottomIds.includes(node.id)).map(toPin)

  const pinned = new Set([...topIds, ...bottomIds])
  document.querySelectorAll<HTMLElement>('[data-pin-hide]').forEach((el) => {
    const id = el.getAttribute('data-pin-hide')
    el.classList.toggle('is-pin-hidden', !!id && pinned.has(id))
  })
}

function sync() {
  scrolled.value = window.scrollY >= 250
  if (raf) return
  raf = requestAnimationFrame(measure)
}

function go(id: string) {
  if (id === 'wifi') {
    window.scrollTo({ top: 0, behavior: 'smooth' })
    return
  }
  document.querySelector(`[data-pin="${id}"]`)?.scrollIntoView({ behavior: 'smooth', block: 'start' })
}

watch(shown, () => nextTick(measure))
watch(() => route.path, () => nextTick(sync))

let layoutObserver: ResizeObserver

onMounted(() => {
  sync()
  // Раскрытие поста сдвигает следующие разделы без прокрутки окна.
  layoutObserver = new ResizeObserver(sync)
  layoutObserver.observe(document.body)
  window.addEventListener('scroll', sync, { passive: true })
  window.addEventListener('resize', sync)
})

onBeforeUnmount(() => {
  layoutObserver.disconnect()
  window.removeEventListener('scroll', sync)
  window.removeEventListener('resize', sync)
  if (raf) cancelAnimationFrame(raf)
})
</script>

<style scoped>
.top-bar {
  --safe: env(safe-area-inset-top);
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 60;
  box-sizing: border-box;
  background: var(--bg);
  opacity: 0;
  visibility: hidden;
  pointer-events: none;
  transition: opacity 0.22s ease, visibility 0.22s ease;
}

.top-bar.is-on {
  opacity: 1;
  visibility: visible;
  pointer-events: auto;
}

.top-bar.has-logo {
  min-height: calc(62px + var(--safe));
  padding: calc(16px + var(--safe)) 0 16px;
}

.top-bar.is-on:not(.has-logo) {
  padding: 10px 0;
}

.site-logo {
  position: absolute;
  top: calc(16px + var(--safe));
  left: 50%;
  width: 84px;
  height: 30px;
  transform: translateX(-50%);
  color: var(--orange);
  background: currentColor;
  -webkit-mask: var(--logo-mask) center / contain no-repeat;
  mask: var(--logo-mask) center / contain no-repeat;
}

.section-back {
  position: absolute;
  top: calc(9px + var(--safe));
  left: 8px;
  display: grid;
  place-items: center;
  width: 44px;
  height: 44px;
}

.section-back:hover,
.site-logo:hover {
  color: var(--orange-hot);
}

.pins--top {
  position: relative;
}

@media (min-width: 940px) {
  .pins {
    display: none;
  }
}

.pins--bottom {
  position: fixed;
  left: 0;
  right: 0;
  bottom: 0;
  z-index: 60;
  padding-top: 10px;
  background: var(--bg);
}

.pins--bottom.is-on {
  padding-bottom: env(safe-area-inset-bottom);
}

.pins__item {
  display: flex;
  align-items: flex-start;
  justify-content: flex-start;
  width: 100%;
  height: 24px;
  margin: 0;
  padding: 0;
  line-height: 16px;
  color: var(--orange);
  font-family: var(--font-sans);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.22em;
  text-align: left;
  text-transform: uppercase;
}

.pin-top-enter-active,
.pin-top-leave-active,
.pin-bottom-enter-active,
.pin-bottom-leave-active,
.pin-top-move,
.pin-bottom-move {
  transition: opacity 0.22s ease, transform 0.22s ease;
}

.pin-top-enter-from,
.pin-top-leave-to,
.pin-bottom-enter-from,
.pin-bottom-leave-to {
  opacity: 0;
}

.pin-top-enter-from,
.pin-top-leave-to {
  transform: translateY(-6px);
}

.pin-bottom-enter-from,
.pin-bottom-leave-to {
  transform: translateY(6px);
}

.pin-top-leave-active,
.pin-bottom-leave-active {
  position: absolute;
  left: 0;
  right: 0;
}
</style>
