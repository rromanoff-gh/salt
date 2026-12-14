<template>
  <main class="jobs">
    <header class="jobs__hero">
      <img class="jobs__photo" :src="photo" alt="" fetchpriority="high" />
      <h1 class="jobs__title">Работать в Соли</h1>
    </header>

    <section class="jobs__body" aria-labelledby="vacancies-title">
      <h2 id="vacancies-title" class="jobs__label">
        Вакансии
        <span class="jobs__line" aria-hidden="true" />
        <span class="jobs__count">{{ pad(vacancies.length) }}</span>
      </h2>
      <div class="jobs__list">
        <details v-for="(item, index) in vacancies" :key="item.id" class="jobs__item">
          <summary class="jobs__role">
            <span class="jobs__index" aria-hidden="true">{{ pad(index + 1) }}</span>
            {{ item.role }}
            <span class="jobs__plus" aria-hidden="true" />
          </summary>
          <p class="jobs__note">{{ item.note }}</p>
        </details>
      </div>
      <a class="jobs__write" href="https://t.me/solkzn" target="_blank" rel="noopener noreferrer">
        Хочу в команду
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true">
          <path d="M3 21 20 4M4 4h16v16" />
        </svg>
      </a>
    </section>
  </main>
</template>

<script setup lang="ts">
import { publicUrl } from '~/utils/publicUrl'

const { vacancies } = useSiteData()
const photo = publicUrl('/images/team-bar.jpg?v=rest')

useHead({ title: 'Вакансии — СОЛЬ' })

function pad(n: number) {
  return String(n).padStart(2, '0')
}
</script>

<style scoped>
.jobs {
  --gutter: max(16px, (100vw - 960px) / 2);
  --index-width: 36px;
  min-height: 100dvh;
  padding: calc(70px + env(safe-area-inset-top)) var(--gutter) calc(36px + env(safe-area-inset-bottom));
}

.jobs__hero {
  isolation: isolate;
  position: relative;
  display: flex;
  align-items: flex-end;
  min-height: clamp(224px, 68vw, 390px);
  padding: 18px 14px;
  clip-path: polygon(0 clamp(36px, 10vw, 64px), calc(100% - 40px) 0, 100% 0, 100% 100%, 0 100%);
}

.jobs__photo,
.jobs__hero::after {
  position: absolute;
  inset: 0;
  z-index: -1;
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: 64% 40%;
}

.jobs__hero::after {
  content: '';
  background: linear-gradient(to top, rgba(9, 9, 9, 0.88), transparent 50%);
}

.jobs__title {
  color: var(--on-photo);
  margin: 0;
  font-size: clamp(22px, 6vw, 30px);
  line-height: 1.15;
  letter-spacing: -0.02em;
  font-weight: 800;
}

.jobs__body {
  margin-top: 28px;
}

.jobs__label {
  display: flex;
  align-items: center;
  gap: 12px;
  margin: 0 0 14px;
  font-size: 12px;
  letter-spacing: 0.22em;
  text-transform: uppercase;
  color: var(--orange);
}

.jobs__line {
  height: 1px;
  flex: 1;
  background: var(--section-rule);
}

.jobs__count {
  font-weight: 500;
  letter-spacing: 0.08em;
  color: var(--meta);
}

.jobs__item {
  border-bottom: 1px solid var(--divider);
  scroll-margin-top: calc(72px + env(safe-area-inset-top));
}

.jobs__role {
  display: grid;
  grid-template-columns: var(--index-width) 1fr auto;
  align-items: center;
  padding: 16px 0;
  font-size: clamp(16px, 4.4vw, 20px);
  letter-spacing: -0.02em;
  line-height: 1.2;
  font-weight: 700;
  list-style: none;
  cursor: pointer;
}

.jobs__role::-webkit-details-marker {
  display: none;
}

.jobs__index {
  font: 500 10px var(--font-mono);
  letter-spacing: 0.08em;
  color: var(--orange);
}

.jobs__plus {
  display: grid;
  place-items: center;
  width: 18px;
  aspect-ratio: 1;
}

.jobs__plus::before,
.jobs__plus::after {
  content: '';
  grid-area: 1 / 1;
  width: 100%;
  height: 1px;
  background: var(--orange);
}

.jobs__plus::after {
  transform: rotate(90deg);
}

.jobs__item[open] .jobs__plus::after {
  transform: rotate(0);
}

@media (prefers-reduced-motion: no-preference) {
  .jobs__plus::after {
    transition: transform 0.2s ease;
  }
}

.jobs__note {
  max-width: 54ch;
  margin: -4px 12px 16px var(--index-width);
  font-size: 14px;
  line-height: 1.5;
  color: var(--text-secondary);
}

.jobs__write {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-top: 24px;
  border: 1px solid var(--line);
  color: var(--orange);
  padding: 14px;
  font-size: 12px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  font-weight: 700;
}

@media (hover: hover) {
  .jobs__write:hover {
    border-color: var(--orange);
    color: var(--orange-hot);
  }

  .jobs__role:hover {
    color: var(--orange-hot);
  }
}

.jobs__role:focus-visible,
.jobs__write:focus-visible {
  outline: 2px solid var(--text);
  outline-offset: 4px;
}

@media (min-width: 800px) {
  .jobs__body {
    display: grid;
    grid-template-columns: minmax(230px, 28%) 1fr;
    column-gap: 8%;
    grid-template-rows: auto 1fr;
  }

  .jobs__label {
    margin-top: 8px;
  }

  .jobs__list {
    grid-area: 1 / 2 / 3;
  }

  .jobs__write {
    align-self: start;
    margin-top: 14px;
  }
}
</style>
