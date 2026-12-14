<template>
  <section :id="pin" class="menu" :class="{ 'is-flow': !overlap }" :aria-label="label">
    <div
      class="menu__stage"
      :class="{ 'is-dragging': dragging }"
      @pointerdown="onPointerDown"
      @pointermove="onPointerMove"
      @pointerup="onPointerUp"
      @pointercancel="onPointerUp"
    >
      <div class="menu__kicker-row" :data-pin="pin" :data-pin-hide="pin" @pointerdown.stop>
        <h2 class="menu__kicker">{{ current.kicker }}</h2>
        <span class="menu__kicker-line" aria-hidden="true" />
        <span class="menu__index">{{ pad(displayIndex + 1) }} / {{ pad(slides.length) }}</span>
      </div>

      <div class="menu__nav" :data-pin-hide="pin" @pointerdown.stop>
        <button type="button" class="menu__arrow" aria-label="Предыдущее" @click="go(-1)">
          <svg viewBox="0 0 24 12" aria-hidden="true">
            <path d="M22 6H3M8 1.5 2.5 6 8 10.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="square" stroke-linejoin="miter" />
          </svg>
        </button>
        <button type="button" class="menu__arrow" aria-label="Следующее" @click="go(1)">
          <svg viewBox="0 0 24 12" aria-hidden="true">
            <path d="M2 6h19M16 1.5 21.5 6 16 10.5" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="square" stroke-linejoin="miter" />
          </svg>
        </button>
      </div>

      <div class="menu__scene">
        <article
          v-for="(slide, index) in reel"
          :key="`${slide.id}-${index}`"
          class="menu__card"
          :class="{
            'is-active': index === active,
            'is-side': Math.abs(loopOffset(index)) === 1,
            'is-far': Math.abs(loopOffset(index)) > 1,
            'is-instant': instant.has(index),
          }"
          :style="cardStyle(index)"
          @click="onCardClick(index)"
        >
          <div class="menu__stroke" aria-hidden="true" />
          <div class="menu__body">
            <img
              class="menu__photo"
              :src="slide.image"
              :alt="slide.title"
              draggable="false"
              :loading="index <= 1 ? 'eager' : 'lazy'"
            />
            <div class="menu__shade" />

            <div v-show="index === active" class="menu__caption">
              <p class="menu__caption-label">{{ caption }}</p>
              <p class="menu__caption-title">
                <template v-for="(line, i) in splitTitle(slide.title)" :key="i">
                  <br v-if="i > 0" />{{ line }}
                </template>
              </p>
            </div>

            <span v-show="index === active" class="menu__mark" aria-hidden="true">
              <i class="menu__mark-h" />
              <i class="menu__mark-v" />
            </span>
          </div>
          <NuxtLink
            v-if="index === active && slide.href.startsWith('/')"
            class="menu__link"
            :to="slide.href"
            :aria-label="`${label}: ${slide.title}`"
            draggable="false"
            @click.capture="moved && $event.preventDefault()"
            @click.stop
          />
        </article>
      </div>
    </div>
  </section>
</template>

<script setup lang="ts">
import type { MenuSlide } from '~/composables/useSiteData'

const props = withDefaults(defineProps<{
  slides: MenuSlide[]
  pin?: string
  label?: string
  caption?: string
  overlap?: boolean
}>(), {
  pin: 'menu',
  label: 'Меню',
  caption: 'Площадка',
  overlap: true,
})

const active = ref(0)
const dragOffset = ref(0)
const dragging = ref(false)
const moved = ref(false)
const startX = ref(0)
const pointerId = ref<number | null>(null)
const instant = ref(new Set<number>())
let instantToken = 0

// Две карточки нельзя разложить по кругу одним экземпляром: копия держит
// соседа и слева, и справа, чтобы «далее» не разворачивало направление.
const reel = computed(() => props.slides.length === 2
  ? [...props.slides, ...props.slides]
  : props.slides)
const displayIndex = computed(() => props.slides.length ? active.value % props.slides.length : 0)
const current = computed(() => props.slides[displayIndex.value] ?? props.slides[0])

function splitTitle(title: string) {
  if (title.includes('\n')) return title.split('\n')
  const parts = title.trim().split(/\s+/)
  if (parts.length < 2) return [title]
  return [parts[0], parts.slice(1).join(' ')]
}

function pad(n: number) {
  return String(n).padStart(2, '0')
}

function go(delta: number) {
  const len = reel.value.length
  if (len < 1) return
  moveTo(active.value + delta)
}

function moveTo(next: number) {
  const len = reel.value.length
  if (len < 1) return
  const previous = reel.value.map((_, index) => loopOffset(index))
  active.value = (next % len + len) % len
  const jumped = new Set<number>()
  reel.value.forEach((_, index) => {
    if (Math.abs(loopOffset(index) - previous[index]) > 1) jumped.add(index)
  })
  instant.value = jumped
  const token = ++instantToken
  requestAnimationFrame(() => requestAnimationFrame(() => {
    if (token === instantToken) instant.value = new Set()
  }))
}

/** Кратчайший сдвиг по кругу (−1 / 0 / +1 при 3 слайдах) */
function loopOffset(index: number) {
  const len = reel.value.length
  let offset = index - active.value
  if (offset > len / 2) offset -= len
  if (offset < -len / 2) offset += len
  return offset
}

/** Зазор между краями соседних слайдов */
const SLIDE_GAP = 30

/**
 * Coverflow: центр лицом, соседи с rotateY.
 * Сдвиг = ширина карточки + 30px (явный отступ между слайдами).
 */
function cardStyle(index: number) {
  const offset = loopOffset(index)
  const abs = Math.abs(offset)
  const drag = dragging.value ? dragOffset.value : 0
  const shift = drag / 200

  const z = abs === 0 ? 60 : -100 - abs * 28
  const rot = (offset + shift * 0.25) * -28
  const scale = abs === 0 ? 1 : 0.92
  const opacity = abs > 1 ? 0 : 1

  return {
    transform: `translate3d(calc(-50% + ${offset} * (100% + ${SLIDE_GAP}px) + ${drag}px), -50%, ${z}px) rotateY(${rot}deg) scale(${scale})`,
    opacity: String(opacity),
    zIndex: String(30 - abs),
  }
}

function onCardClick(index: number) {
  if (moved.value) return
  if (index !== active.value) {
    moveTo(index)
    return
  }
  const href = reel.value[index]?.href
  if (!href) return
  if (href.startsWith('#')) document.querySelector(href)?.scrollIntoView({ behavior: 'smooth' })
  else window.location.assign(href)
}

function endDrag() {
  if (!dragging.value) return
  const dx = dragOffset.value
  if (dx < -36) go(1)
  else if (dx > 36) go(-1)
  dragging.value = false
  dragOffset.value = 0
  pointerId.value = null
  if (moved.value) window.setTimeout(() => { moved.value = false }, 90)
}

function onPointerDown(event: PointerEvent) {
  if (!event.isPrimary) return
  if (event.pointerType === 'mouse' && event.button !== 0) return
  dragging.value = true
  moved.value = false
  startX.value = event.clientX
  dragOffset.value = 0
  pointerId.value = event.pointerId
  // Захват на самой карточке сохраняет адресата клика при коротком касании.
  if (event.target instanceof Element) event.target.setPointerCapture(event.pointerId)
}

function onPointerMove(event: PointerEvent) {
  if (!dragging.value) return
  if (pointerId.value !== null && event.pointerId !== pointerId.value) return
  const dx = event.clientX - startX.value
  if (!moved.value && Math.abs(dx) > 4) {
    // После начала свайпа клик должен получить контейнер, а не ссылка под пальцем.
    if (event.currentTarget instanceof Element) event.currentTarget.setPointerCapture(event.pointerId)
    moved.value = true
  }
  dragOffset.value = dx
  if (moved.value) event.preventDefault()
}

function onPointerUp(event: PointerEvent) {
  if (pointerId.value !== null && event.pointerId !== pointerId.value) return
  if (event.type === 'pointercancel') dragOffset.value = 0
  endDrag()
}
</script>

<style scoped>
.menu {
  /*
    Mock card shape (user geometry):
    A(w-60,0) B(w,0) C(w,h) D(0,h) F(0,50)
    AB=40px, F=50px, stroke=1px, ∠B=∠C=∠D=90°
  */
  --ab: 40px;
  --f: 50px;
  --stroke: 0.25px;
  --card-w: min(calc(78vw - 50px), 270px);
  --card-h: calc(var(--card-w) / 1.12);
  position: relative;
  margin-top: -72px;
  padding: 0 16px 4px;
  width: 100%;
  max-width: 100%;
  box-sizing: border-box;
}

.menu.is-flow {
  margin-top: 36px;
}

.menu__kicker-row {
  position: absolute;
  top: calc(50% - var(--card-h) / 2);
  left: 0;
  width: calc(50% - 16px - 40px);
  z-index: 8;
  display: flex;
  align-items: center;
  gap: 12px;
  pointer-events: none;
}

.menu__kicker {
  margin: 0;
  flex-shrink: 0;
  color: var(--orange);
  font-family: var(--font-sans);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.22em;
  text-transform: uppercase;
}

.menu__kicker-line {
  display: block;
  height: 1px;
  flex: 1;
  min-width: 12px;
  background: var(--section-rule);
}

.menu__index {
  flex-shrink: 0;
  font-family: var(--font-sans);
  font-size: 12px;
  font-weight: 500;
  letter-spacing: 0.08em;
  color: var(--meta);
}

.menu__stage {
  position: relative;
  height: calc(var(--card-h) + 20px);
  margin: 4px 0 0;
  width: 100%;
  max-width: 100%;
  touch-action: pan-y pinch-zoom;
  cursor: grab;
  user-select: none;
  -webkit-user-select: none;
}

.menu__nav {
  --arrow-w: clamp(18px, calc(var(--card-w) * 0.078), 28px);
  --arrow-h: clamp(10px, calc(var(--card-w) * 0.048), 14px);
  position: absolute;
  top: calc(50% - var(--card-h) / 2);
  right: 16px;
  z-index: 8;
  display: flex;
  flex-direction: row;
  align-items: center;
  gap: 10px;
  padding: 4px 2px;
  pointer-events: auto;
}

.menu__arrow {
  display: grid;
  place-items: center;
  padding: 4px 6px;
  color: var(--orange);
  line-height: 0;
}

.menu__arrow svg {
  width: var(--arrow-w);
  height: var(--arrow-h);
  display: block;
  overflow: visible;
}


.menu__stage.is-dragging {
  cursor: grabbing;
}

.menu__stage.is-dragging .menu__card {
  transition: none;
}

.menu__scene {
  position: absolute;
  inset: 0;
  perspective: 900px;
  perspective-origin: 50% 50%;
  transform-style: preserve-3d;
}

.menu__card {
  --trap: polygon(
    calc(100% - var(--ab)) 0,
    100% 0,
    100% 100%,
    0 100%,
    0 var(--f)
  );
  --trap-in: polygon(
    calc(100% - var(--ab) + var(--stroke)) var(--stroke),
    calc(100% - var(--stroke)) var(--stroke),
    calc(100% - var(--stroke)) calc(100% - var(--stroke)),
    var(--stroke) calc(100% - var(--stroke)),
    var(--stroke) calc(var(--f) + var(--stroke))
  );
  position: absolute;
  left: 50%;
  top: 50%;
  width: var(--card-w);
  height: var(--card-h);
  border-radius: 0;
  overflow: visible;
  background: transparent;
  border: none;
  transform-origin: center center;
  transform-style: preserve-3d;
  backface-visibility: hidden;
  cursor: pointer;
  filter: var(--card-shadow);
  transition:
    transform 0.58s cubic-bezier(0.22, 1, 0.36, 1),
    opacity 0.35s ease,
    filter 0.35s ease;
  will-change: transform;
}

.menu__card.is-active {
  filter:
    drop-shadow(0 0 2px rgba(255, 107, 22, 0.12))
    var(--card-shadow);
}

.menu__card.is-far {
  pointer-events: none;
}

.menu__card.is-instant {
  transition: none;
}

.menu__link {
  position: absolute;
  inset: 0;
  z-index: 2;
}

.menu__link:focus-visible {
  outline: 2px solid var(--orange);
  outline-offset: 3px;
}

.menu__stroke {
  position: absolute;
  inset: 0;
  background: rgba(255, 255, 255, 0.16);
  clip-path: var(--trap);
}

.menu__card.is-active .menu__stroke {
  background: var(--orange);
}

.menu__card.is-side .menu__stroke {
  background: rgba(255, 255, 255, 0.1);
}

.menu__body {
  position: absolute;
  inset: 0;
  clip-path: var(--trap-in);
  overflow: hidden;
  background: #0a0a0a;
}

.menu__photo {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center;
  pointer-events: none;
  filter: saturate(0.95) brightness(0.85);
}

.menu__card.is-active .menu__photo {
  filter: saturate(1.05) brightness(0.95);
}

.menu__card.is-side .menu__photo {
  filter: grayscale(0.65) brightness(0.4);
}

.menu__shade {
  position: absolute;
  inset: 0;
  pointer-events: none;
  background:
    linear-gradient(105deg, rgba(9, 9, 9, 0.55) 0%, rgba(9, 9, 9, 0.15) 36%, transparent 58%),
    linear-gradient(180deg, transparent 48%, rgba(9, 9, 9, 0.62) 100%);
}

.menu__card.is-side .menu__shade {
  background: rgba(9, 9, 9, 0.22);
}

.menu__caption {
  position: absolute;
  left: 14px;
  right: 36px;
  top: calc(var(--f) + 8px);
  bottom: 14px;
  z-index: 1;
  display: flex;
  flex-direction: column;
  justify-content: flex-end;
  gap: 8px;
  padding-bottom: 16px;
  pointer-events: none;
}

#menu .menu__caption {
  padding-bottom: 6px;
}

#menu .menu__caption::before {
  content: "";
  position: absolute;
  left: -14px;
  right: -36px;
  bottom: -14px;
  height: 62%;
  z-index: 0;
  pointer-events: none;
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  background: linear-gradient(to top, rgba(9, 9, 9, 0.42), rgba(9, 9, 9, 0.08) 70%, transparent);
  -webkit-mask-image: linear-gradient(to top, #000 42%, transparent);
  mask-image: linear-gradient(to top, #000 42%, transparent);
}

#menu .menu__caption-label,
#menu .menu__caption-title {
  position: relative;
  z-index: 1;
}

.menu__caption-label {
  margin: 0;
  color: var(--orange);
  font-family: var(--font-sans);
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 0.22em;
  text-transform: uppercase;
}

.menu__caption-title {
  margin: 0;
  max-width: 12ch;
  font-size: clamp(16px, 4.4vw, 20px);
  line-height: 1.15;
  font-weight: 800;
  letter-spacing: -0.02em;
  color: rgba(241, 234, 225, 0.95);
  text-shadow: 0 2px 14px rgba(0, 0, 0, 0.55);
}

/* прицел из макета: тонкий +, центр оранжевый → концы светлее */
.menu__mark {
  position: absolute;
  right: 18px;
  bottom: 18px;
  width: 18px;
  height: 18px;
  z-index: 1;
  pointer-events: none;
}

.menu__mark-h,
.menu__mark-v {
  position: absolute;
  display: block;
  pointer-events: none;
}

.menu__mark-h {
  left: 0;
  top: 50%;
  width: 100%;
  height: 1px;
  transform: translateY(-50%);
  background: linear-gradient(
    90deg,
    rgba(241, 234, 225, 0.55) 0%,
    var(--orange) 42%,
    var(--orange) 58%,
    rgba(241, 234, 225, 0.55) 100%
  );
}

.menu__mark-v {
  top: 0;
  left: 50%;
  width: 1px;
  height: 100%;
  transform: translateX(-50%);
  background: linear-gradient(
    180deg,
    rgba(241, 234, 225, 0.55) 0%,
    var(--orange) 42%,
    var(--orange) 58%,
    rgba(241, 234, 225, 0.55) 100%
  );
}

@media (min-width: 768px) {
  .menu {
    --card-w: 310px;
  }
}

@media (min-width: 940px) {
  .menu {
    --card-w: calc((min(100vw, 972px) - 32px) * 840 / 900);
    --card-h: calc(var(--card-w) / 2.24);
    --menu-drop: calc(30px + var(--card-h) / 28);
  }

  .menu .menu__stage {
    height: calc(var(--card-h) + 20px + var(--menu-drop));
  }

  .menu .menu__kicker-row,
  .menu .menu__nav {
    top: calc(50% - var(--card-h) / 2 - var(--menu-drop) / 2 + 35px);
  }

  .menu .menu__card {
    top: calc(50% + var(--menu-drop) / 2);
  }
}

@media (prefers-reduced-motion: reduce) {
  .menu__card {
    transition: none;
  }
}
</style>
