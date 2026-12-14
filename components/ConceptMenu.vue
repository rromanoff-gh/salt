<script setup lang="ts">
import type { MenuSlide } from '~/composables/useSiteData'

const props = defineProps<{ slides: MenuSlide[] }>()
const emit = defineEmits<{ select: [slide: MenuSlide] }>()
const active = ref(0)
const drag = ref(0)
let startX = 0
let pointer: number | null = null
let swiped = false
const labels: Record<string, string> = {
  restaurant: 'Кухня и бар',
  yard: 'Под открытым небом',
  marat: 'Подполье',
}

function step(delta: number) {
  const count = props.slides.length
  active.value = (active.value + delta + count) % count
}

function offset(index: number) {
  const count = props.slides.length
  const distance = (index - active.value + count) % count
  return distance > count / 2 ? distance - count : distance
}

function begin(event: PointerEvent) {
  if (!event.isPrimary || event.button !== 0 || window.matchMedia('(min-width: 720px)').matches) return
  swiped = false
  pointer = event.pointerId
  startX = event.clientX
  const card = event.currentTarget as HTMLElement
  card.setPointerCapture(pointer)
}

function move(event: PointerEvent) {
  if (event.pointerId !== pointer) return
  drag.value = event.clientX - startX
  if (Math.abs(drag.value) > 6) swiped = true
}

function finish(event: PointerEvent) {
  if (event.pointerId !== pointer) return
  if (event.type === 'pointerup' && Math.abs(drag.value) > 36) step(-Math.sign(drag.value))
  pointer = null
  drag.value = 0
}

function select(event: MouseEvent, index: number) {
  const desktop = window.matchMedia('(min-width: 720px)').matches
  if (!desktop && swiped && event.detail) return
  if (desktop || index === active.value) {
    emit('select', props.slides[index])
  } else {
    active.value = index
  }
}
</script>

<template>
  <section id="menu" aria-labelledby="menu-title">
    <div class="section-heading wrap">
      <h2 id="menu-title">Меню</h2>
      <span class="count" aria-live="polite">
        <b>{{ String(active + 1).padStart(2, '0') }}</b> / {{ String(slides.length).padStart(2, '0') }}
      </span>
      <div class="controls">
        <button type="button" aria-label="Предыдущая площадка" @click="step(-1)">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M22 12H2m8-8-8 8 8 8" /></svg>
        </button>
        <button type="button" aria-label="Следующая площадка" @click="step(1)">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12h20m-8-8 8 8-8 8" /></svg>
        </button>
      </div>
    </div>
    <div class="track wrap" :class="{ dragging: drag }" :style="{ '--drag': `${drag}px` }">
      <button
        v-for="(slide, index) in slides"
        :key="slide.id"
        class="place"
        type="button"
        :class="{ side: active !== index }"
        :style="{ '--position': offset(index) }"
        :aria-label="slide.title"
        @pointerdown="begin"
        @pointermove="move"
        @pointerup="finish"
        @pointercancel="finish"
        @click="select($event, index)"
      >
        <span class="photo"><img :src="slide.image" alt="" draggable="false" /></span>
        <span class="caption">
          <small>{{ labels[slide.id] }}</small>
          {{ slide.title }}
        </span>
        <span class="open" aria-hidden="true">
          <svg viewBox="0 0 24 24"><path d="M5 19 19 5M5.5 5H19v13.5" /></svg>
        </span>
      </button>
    </div>
  </section>
</template>

<style scoped>
section {
  overflow: clip;
}

.count {
  margin: 5px auto 0 16px;
  color: #a59f9a;
  font: 500 12px/1 var(--font-mono);
}

.count b {
  color: var(--accent);
}

.controls {
  display: flex;
  gap: 8px;
}

.controls button, .open {
  width: 44px;
  height: 44px;
  border: 1px solid #ffffff42;
  border-radius: 50%;
  display: grid;
  place-items: center;
  transition: color .2s, background .2s, border-color .2s;
}

.controls button:last-child {
  color: var(--accent);
  border-color: rgba(255, 107, 22, 0.62);
}

.track {
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  justify-items: center;
  user-select: none;
}

.place {
  --cut: clamp(26px, 8vw, 42px);
  --pad: clamp(16px, 4.5vw, 24px);
  grid-area: 1 / 1;
  position: relative;
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  width: min(78vw, 420px);
  aspect-ratio: 1.3;
  padding: var(--pad);
  background: linear-gradient(155deg, var(--orange) 12%, rgba(255, 107, 22, 0.45) 45%, rgba(255, 107, 22, 0.19) 86%);
  touch-action: pan-y pinch-zoom;
  transition: transform .5s cubic-bezier(.2,.8,.22,1), filter .3s;
}

.place, .photo {
  clip-path: polygon(0 var(--cut), 86% 0, 100% 0, 100% 100%, 0 100%);
}

.place:focus-visible {
  background: var(--accent);
}

.photo {
  position: absolute;
  inset: 1px;
  background: #100d0c;
}

.photo img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: 74% center;
  transition: transform .5s;
}

.photo::after {
  content: '';
  position: absolute;
  inset: 0;
  background: linear-gradient(180deg, transparent 35%, #0805044d 52%, #080504ef);
}

.caption {
  position: relative;
  display: grid;
  gap: 7px;
  text-align: left;
  font: 800 clamp(20px, 6vw, 28px)/1.1 var(--font-sans);
  letter-spacing: -.04em;
}

small {
  display: flex;
  align-items: center;
  gap: 8px;
  color: var(--accent);
  font: 600 10px/1.2 var(--font-mono);
  text-transform: uppercase;
  letter-spacing: .13em;
}

small::before {
  content: '';
  width: 20px;
  height: 1px;
  background: currentColor;
}

.open {
  position: relative;
  width: 38px;
  height: 38px;
  color: var(--accent);
  border-color: var(--accent);
  background: #15100b99;
}

@media (hover: hover) {
  .controls button:hover, .place:hover .open {
    background: var(--accent);
    border-color: var(--accent);
    color: #090909;
  }

  .place:hover img {
    transform: scale(1.045);
  }
}

@media (width < 720px) {
  .place {
    z-index: 1;
    transform: translateX(calc(var(--position) * (100% + 12px) + var(--drag)));
  }

  .side {
    z-index: 0;
    filter: brightness(.5) saturate(.65);
    transform: translateX(calc(var(--position) * (96% + 12px) + var(--drag))) scale(.92);
  }

  .side:not(:focus-visible) {
    background: #ffffff38;
  }

  .side .caption, .side .open {
    visibility: hidden;
  }

  .dragging .place {
    transition: none;
  }
}

@media (width < 720px) and (height < 720px) {
  .place {
    aspect-ratio: 1.45;
  }
}

@media (min-width: 720px) {
  .count, .controls {
    display: none;
  }

  .track {
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 18px;
  }

  .place {
    grid-area: auto;
    width: 100%;
    aspect-ratio: 1.2;
    --pad: clamp(12px, 1.6vw, 22px);
    touch-action: auto;
  }

  .caption {
    font-size: clamp(17px, 2.2vw, 26px);
  }
}

@media (prefers-reduced-motion: reduce) {
  .place, .photo img {
    transition: none;
  }
}
</style>
