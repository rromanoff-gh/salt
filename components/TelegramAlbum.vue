<template>
  <button type="button" class="cover" aria-haspopup="dialog" :aria-label="images[0].alt" @click="open(0)">
    <img :src="images[0].src" :alt="images[0].alt" loading="lazy" />
  </button>
  <div class="thumbnails">
    <button
      v-for="(image, i) in images.slice(1)"
      :key="image.src"
      type="button"
      aria-haspopup="dialog"
      :aria-label="image.alt"
      @click="open(i + 1)"
    >
      <img :src="image.src" :alt="image.alt" loading="lazy" />
    </button>
  </div>
  <dialog
    ref="dialog"
    class="viewer"
    aria-label="Галерея поста"
    @click.self="dialog?.close()"
    @keydown.left.prevent="move(-1)"
    @keydown.right.prevent="move(1)"
    @close="current = null"
  >
    <template v-if="current !== null">
      <img
        class="viewer__image"
        :src="images[current].src"
        :alt="images[current].alt"
        @touchstart.passive="startX = $event.touches[0].clientX"
        @touchend.passive="swipe"
      />
      <div class="viewer__bar">
        <button type="button" aria-label="Предыдущее фото" @click="move(-1)">←</button>
        <span aria-live="polite">{{ current + 1 }} / {{ images.length }}</span>
        <button type="button" aria-label="Следующее фото" @click="move(1)">→</button>
        <button type="button" aria-label="Закрыть галерею" autofocus @click="dialog?.close()">×</button>
      </div>
    </template>
  </dialog>
</template>

<script setup lang="ts">
import type { PostImage } from '~/data/telegramPosts'

const props = defineProps<{ images: PostImage[] }>()
const emit = defineEmits<{ viewing: [open: boolean] }>()
const dialog = ref<HTMLDialogElement>()
const current = ref<number | null>(null)
let startX = 0

watch(() => current.value !== null, open => emit('viewing', open))

async function open(index: number) {
  current.value = index
  await nextTick()
  dialog.value?.showModal()
}

function move(step: number) {
  if (current.value === null) return
  current.value = (current.value + step + props.images.length) % props.images.length
}

function swipe(event: TouchEvent) {
  const distance = event.changedTouches[0].clientX - startX
  if (Math.abs(distance) > 44) move(distance < 0 ? 1 : -1)
}
</script>

<style scoped>
.cover {
  align-self: start;
}

.thumbnails {
  display: grid;
  grid-column: 1 / -1;
  grid-template-columns: repeat(5, 1fr);
  gap: 6px;
}

.cover img,
.thumbnails img {
  width: 100%;
  aspect-ratio: 9 / 16;
  object-fit: contain;
}

.cover:is(:hover, :focus-visible),
.thumbnails button:is(:hover, :focus-visible) {
  outline: 1px solid var(--orange);
  outline-offset: 2px;
}

@media (min-width: 720px) {
  .cover {
    grid-row: 1 / -1;
  }

  .thumbnails {
    grid-area: 2 / 2;
    max-width: 350px;
  }
}

:global(html:has(.viewer[open])) {
  overflow: hidden;
}

.viewer {
  width: 100%;
  height: 100dvh;
  max-width: none;
  max-height: none;
  border: 0;
  padding: env(safe-area-inset-top) 0 env(safe-area-inset-bottom);
  background: transparent;
  color: var(--text);
}

.viewer::backdrop {
  background: var(--bg);
}

.viewer[open] {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
}

.viewer__image {
  min-height: 0;
  object-fit: contain;
  touch-action: pinch-zoom;
}

.viewer__bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  width: min(100%, 360px);
  flex: none;
  font: 12px var(--font-mono);
}

.viewer__bar button {
  width: 52px;
  height: 52px;
  font: 24px var(--font-sans);
  color: var(--orange);
}
</style>
