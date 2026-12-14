<template>
  <div class="idea">
    <div
      class="idea__viewport"
      @pointerdown="onPointerDown"
      @pointermove="onPointerMove"
      @pointerup="onPointerUp"
      @pointercancel="onPointerUp"
      @pointerleave="onPointerUp"
    >
      <div
        class="idea__track"
        :style="{ transform: `translateX(calc(-${active * 100}% + ${dragOffset}px))` }"
      >
        <article
          v-for="(slide, index) in slides"
          :key="slide.id"
          class="card"
          :class="[`card--${variant}`, `card--${slide.id}`]"
        >
          <img class="card__img" :src="slide.image" :alt="slide.title" />

          <!-- 1 кино: почти голое фото, имя крошечное -->
          <div v-if="variant === 1" class="lay lay--film">
            <p class="t t--sm">{{ slide.title }}</p>
          </div>

          <!-- 2 афиша: огромный шрифт на полкарточки -->
          <div v-else-if="variant === 2" class="lay lay--poster">
            <p class="t t--xl">{{ shortName(slide) }}</p>
          </div>

          <!-- 3 полярoid: фото + отдельная чёрная плашка -->
          <div v-else-if="variant === 3" class="lay lay--polar">
            <p class="t t--md">{{ slide.title }}</p>
          </div>

          <!-- 4 раскол: текст слева, фото справа -->
          <div v-else-if="variant === 4" class="lay lay--split">
            <p class="k">меню</p>
            <p class="t t--md">{{ slide.title }}</p>
          </div>

          <!-- 5 билет: линия и номер -->
          <div v-else-if="variant === 5" class="lay lay--ticket">
            <p class="idx">{{ pad(index) }}</p>
            <p class="t t--md">{{ slide.title }}</p>
            <span class="line" />
            <span class="go">меню</span>
          </div>

          <!-- 6 центр, буквы вразрядку -->
          <div v-else-if="variant === 6" class="lay lay--center">
            <p class="t t--wide">{{ slide.title }}</p>
          </div>

          <!-- 7 водяной знак номера -->
          <div v-else-if="variant === 7" class="lay lay--mark">
            <p class="ghost">{{ pad(index) }}</p>
            <p class="t t--sm">{{ slide.title }}</p>
          </div>

          <!-- 8 вертикальная подпись -->
          <div v-else-if="variant === 8" class="lay lay--vert">
            <p class="t t--vert">{{ slide.title }}</p>
          </div>

          <!-- 9 стекло снизу -->
          <div v-else-if="variant === 9" class="lay lay--glass">
            <p class="t t--md">{{ slide.title }}</p>
            <span class="go">→</span>
          </div>

          <!-- 10 текущий -->
          <div v-else class="lay lay--now">
            <p class="k">{{ slide.kicker }}</p>
            <p class="t t--md">{{ slide.title }}</p>
            <span class="btn">Открыть →</span>
            <span class="c c-tl" /><span class="c c-tr" /><span class="c c-bl" /><span class="c c-br" />
          </div>
        </article>
      </div>
    </div>
    <div class="idea__dots">
      <button
        v-for="(slide, index) in slides"
        :key="slide.id"
        type="button"
        class="idea__dot"
        :class="{ 'is-active': index === active }"
        :aria-label="slide.title"
        @click="active = index"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import type { MenuSlide } from '~/composables/useSiteData'

const props = defineProps<{
  slides: MenuSlide[]
  variant: number
}>()

const active = ref(0)
const dragOffset = ref(0)
const startX = ref(0)
const dragging = ref(false)

function pad(i: number) {
  return String(i + 1).padStart(2, '0')
}

function shortName(slide: MenuSlide) {
  if (slide.id === 'restaurant') return 'Соль'
  if (slide.id === 'yard') return 'Двор'
  return 'Марат'
}

function onPointerDown(event: PointerEvent) {
  dragging.value = true
  startX.value = event.clientX
  dragOffset.value = 0
  ;(event.currentTarget as HTMLElement).setPointerCapture?.(event.pointerId)
}

function onPointerMove(event: PointerEvent) {
  if (!dragging.value) return
  dragOffset.value = event.clientX - startX.value
}

function onPointerUp() {
  if (!dragging.value) return
  const threshold = 56
  if (dragOffset.value < -threshold && active.value < props.slides.length - 1) {
    active.value += 1
  } else if (dragOffset.value > threshold && active.value > 0) {
    active.value -= 1
  }
  dragOffset.value = 0
  dragging.value = false
}
</script>

<style scoped>
.idea__viewport {
  overflow: hidden;
  touch-action: pan-y;
  cursor: grab;
}
.idea__track {
  display: flex;
  transition: transform 0.28s ease;
}
.card {
  position: relative;
  flex: 0 0 100%;
  height: 275px;
  overflow: hidden;
  border-radius: 14px;
  background: #0a0a0a;
  border: 1px solid rgba(255, 107, 22, 0.3);
}
.card__img {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
}
.card--restaurant .card__img {
  object-position: 50% 40%;
  filter: brightness(1.1);
}
.lay {
  position: absolute;
  inset: 0;
  z-index: 1;
}
.t {
  margin: 0;
  font-weight: 800;
  line-height: 0.95;
  text-shadow: 0 2px 14px #000;
}
.t--sm { font-size: 15px; }
.t--md { font-size: 22px; }
.t--xl { font-size: 64px; text-transform: uppercase; letter-spacing: -0.03em; }
.t--wide { font-size: 18px; letter-spacing: 0.28em; text-transform: uppercase; }
.t--vert {
  font-size: 18px;
  writing-mode: vertical-rl;
  transform: rotate(180deg);
  letter-spacing: 0.18em;
  text-transform: uppercase;
}
.k {
  margin: 0 0 8px;
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  color: var(--orange);
}
.idx {
  margin: 0;
  font-family: var(--font-mono);
  font-size: 12px;
  color: var(--orange);
}
.go {
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--orange);
}
.btn {
  margin-top: 14px;
  display: inline-flex;
  padding: 7px 12px;
  border: 1px solid var(--orange);
  border-radius: 6px;
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--orange);
}
.line {
  display: block;
  width: 48px;
  height: 1px;
  margin: 10px 0;
  background: var(--orange);
}

.lay--film {
  display: flex;
  align-items: flex-end;
  padding: 16px;
  background: linear-gradient(180deg, transparent 70%, rgba(0, 0, 0, 0.55) 100%);
}

.lay--poster {
  display: flex;
  align-items: flex-end;
  padding: 8px 12px 10px;
  background: linear-gradient(180deg, transparent 35%, rgba(0, 0, 0, 0.75) 100%);
}

.lay--polar {
  display: flex;
  align-items: flex-end;
  padding: 0;
}
.lay--polar .t {
  width: 100%;
  padding: 12px 16px;
  background: #0a0a0a;
  text-shadow: none;
}

.lay--split {
  width: 46%;
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: 18px 16px;
  background: #0a0a0a;
}
.card--4 .card__img {
  left: 46%;
  width: 54%;
}

.lay--ticket {
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: 22px;
  background: linear-gradient(90deg, rgba(0, 0, 0, 0.72) 0%, transparent 70%);
}

.lay--center {
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
  padding: 16px;
  background: rgba(0, 0, 0, 0.35);
}

.lay--mark .ghost {
  position: absolute;
  right: 8px;
  top: 50%;
  transform: translateY(-50%);
  margin: 0;
  font-size: 120px;
  font-weight: 800;
  line-height: 1;
  color: rgba(255, 107, 22, 0.22);
  pointer-events: none;
}
.lay--mark {
  display: flex;
  align-items: flex-end;
  padding: 16px;
  background: linear-gradient(180deg, transparent 60%, rgba(0, 0, 0, 0.65) 100%);
}

.lay--vert {
  display: flex;
  align-items: stretch;
  justify-content: flex-start;
  padding: 14px 10px;
  background: linear-gradient(90deg, rgba(0, 0, 0, 0.55) 0%, transparent 40%);
}

.lay--glass {
  display: flex;
  align-items: center;
  justify-content: space-between;
  top: auto;
  height: 56px;
  padding: 0 16px;
  background: rgba(8, 5, 3, 0.72);
}

.lay--now {
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: 24px;
  background: linear-gradient(90deg, rgba(8, 4, 2, 0.88) 0%, rgba(8, 4, 2, 0.4) 55%, transparent 100%);
}
.c {
  position: absolute;
  width: 14px;
  height: 14px;
}
.c-tl { top: 8px; left: 8px; border-top: 1.5px solid var(--orange); border-left: 1.5px solid var(--orange); }
.c-tr { top: 8px; right: 8px; border-top: 1.5px solid var(--orange); border-right: 1.5px solid var(--orange); }
.c-bl { bottom: 8px; left: 8px; border-bottom: 1.5px solid var(--orange); border-left: 1.5px solid var(--orange); }
.c-br { bottom: 8px; right: 8px; border-bottom: 1.5px solid var(--orange); border-right: 1.5px solid var(--orange); }

.idea__dots {
  display: flex;
  justify-content: center;
  gap: 8px;
  margin-top: 12px;
}
.idea__dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.22);
}
.idea__dot.is-active {
  background: var(--orange);
}
</style>
