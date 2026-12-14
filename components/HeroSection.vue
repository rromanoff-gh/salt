<template>
  <header class="hero" :class="{ 'hero--light': light }">
    <a id="wifi" class="hero__wifi" :style="wifiMask" href="#wifi" data-pin="wifi" data-pin-hide="wifi" aria-label="Wi-Fi"></a>

    <div class="hero__media">
      <picture
        v-for="mirror in [true, false]"
        :key="String(mirror)"
        class="hero__picture"
        :class="{ 'hero__picture--mirror': mirror }"
        :aria-hidden="mirror"
      >
        <source
          v-if="!light"
          type="image/webp"
          :srcset="webpSrcset"
          sizes="100vw"
        />
        <img
          class="hero__image"
          :src="light ? lightImage(1280) : nightImage"
          :srcset="light ? lightSrcset : jpegSrcset"
          sizes="100vw"
          width="1024"
          height="576"
          :alt="mirror ? '' : light ? 'Неоновая вывеска «Соль»' : 'Вечер в Соли'"
          :fetchpriority="mirror ? 'auto' : 'high'"
          decoding="async"
        />
      </picture>
      <div v-if="!light" class="hero__veil" />
      <div v-if="!light" class="hero__scan" aria-hidden="true" />
    </div>

  </header>
</template>

<script setup lang="ts">
import { publicUrl } from '~/utils/publicUrl'

const light = inject<Ref<boolean>>('lightTheme')
const lightImage = (width: number) => publicUrl(`/images/hero/hero-light-${width}.webp?v=glass`)
const nightImage = publicUrl('/images/hero/hero-1024.jpg')
const lightSrcset = [1280, 2560, 3840].map(w => `${lightImage(w)} ${w}w`).join(', ')
const widths = [640, 900, 1024] as const
const webpSrcset = widths.map((w) => `${publicUrl(`/images/hero/hero-${w}.webp`)} ${w}w`).join(', ')
const jpegSrcset = widths.map((w) => `${publicUrl(`/images/hero/hero-${w}.jpg`)} ${w}w`).join(', ')
const wifiMask = { '--wifi-mask': `url("${publicUrl('/images/wifi-mark.png?v=notm')}")` }
</script>

<style scoped>
.hero {
  position: sticky;
  top: 0;
  z-index: 0;
  width: 100%;
  height: min(43.4svh, 364px);
  min-height: 252px;
  overflow: hidden;
  background: #050505;
}

@supports (animation-timeline: scroll()) {
  .hero {
    position: relative;
    animation: hero-pin linear both;
    animation-timeline: scroll(root);
    animation-range: 0 200px;
  }

  @keyframes hero-pin {
    from {
      transform: translate3d(0, 0, 0);
    }
    to {
      transform: translate3d(0, 200px, 0);
    }
  }
}

.hero__wifi {
  position: absolute;
  top: 14px;
  left: 50%;
  z-index: 4;
  display: block;
  width: 52px;
  height: 36px;
  transform: translateX(-50%);
  background: var(--orange);
  -webkit-mask: var(--wifi-mask) center / 100% 100% no-repeat;
  mask: var(--wifi-mask) center / 100% 100% no-repeat;
  filter: drop-shadow(0 2px 8px rgba(0, 0, 0, 0.55)) drop-shadow(0 0 10px rgba(255, 107, 22, 0.35));
  transition: filter 0.2s ease, transform 0.2s ease, background-color 0.2s ease;
}

.hero__wifi:hover {
  transform: translateX(-50%) scale(1.04);
  filter: drop-shadow(0 2px 8px rgba(0, 0, 0, 0.55)) drop-shadow(0 0 14px rgba(255, 107, 22, 0.5));
}

.hero__media {
  position: absolute;
  inset: 0;
}

.hero__picture {
  position: absolute;
  inset: 0;
  display: block;
  width: 100%;
  height: 100%;
}

.hero__image {
  --crop: 42%;
  position: absolute;
  left: 50%;
  top: 0;
  width: 100%;
  height: 100%;
  max-width: none;
  object-fit: cover;
  /* Верх неона на 8,1% ширины кадра. В зеркальную полосу должны попадать только тросы. */
  object-position: 50% clamp(var(--crop), calc(46px - 8.1vw), 0px);
  transform: translate3d(-50%, 30px, 0) scale(1);
  transform-origin: center top;
  backface-visibility: hidden;
}

.hero__picture--mirror .hero__image {
  transform: translate3d(-50%, 30px, 0) scaleY(-1);
}

.hero__veil {
  position: absolute;
  inset: 0;
  background:
    linear-gradient(
      180deg,
      rgba(5, 5, 5, 0.4) 0%,
      rgba(5, 5, 5, 0.1) 22%,
      rgba(5, 5, 5, 0.15) 48%,
      rgba(5, 5, 5, 0.55) 78%,
      #050505 100%
    ),
    radial-gradient(ellipse 85% 42% at 50% 22%, rgba(255, 107, 22, 0.12), transparent 70%);
}

.hero__scan {
  position: absolute;
  inset: 0;
  background: repeating-linear-gradient(
    180deg,
    transparent 0,
    transparent 3px,
    rgba(0, 0, 0, 0.08) 3px,
    rgba(0, 0, 0, 0.08) 4px
  );
  opacity: 0.28;
  pointer-events: none;
  mix-blend-mode: multiply;
}

@media (min-width: 768px) {
  .hero {
    height: min(49svh, 504px);
    min-height: 336px;
  }

  .hero__image {
    --crop: 36%;
  }
}

@media (min-width: 1200px) {
  .hero {
    height: min(54.6svh, 602px);
    min-height: max(336px, calc(12vw + 160px));
  }

  .hero__image {
    --crop: 34%;
  }
}

.hero--light {
  background: var(--bg);
}

.hero--light .hero__wifi {
  top: calc(14px + env(safe-area-inset-top));
  background: var(--orange);
  filter: none;
}
</style>
