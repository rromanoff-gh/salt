<template>
  <section id="team" class="team" aria-labelledby="team-title">
    <header class="team__head">
      <div class="team__label" data-pin="team" data-pin-hide="team">
        <h2 id="team-title" class="team__kicker">Команда</h2>
        <span class="team__line" aria-hidden="true" />
      </div>
    </header>

    <NuxtLink to="/vacancies" class="team__panel">
      <img class="team__photo" :src="photo" alt="" loading="lazy" />
      <span class="team__caption">
        <span class="team__name">Вакансии</span>
        <span class="team__count">{{ vacancyCount }}</span>
      </span>
      <svg class="team__arrow" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">
        <path d="M4 28 27 5M6 5h21v21" />
      </svg>
    </NuxtLink>
  </section>
</template>

<script setup lang="ts">
import { publicUrl } from '~/utils/publicUrl'

const { vacancies } = useSiteData()
const photo = publicUrl('/images/team-bar.jpg?v=rest')
const vacancyCount = computed(() => {
  const count = vacancies.length
  switch (new Intl.PluralRules('ru').select(count)) {
    case 'one': return `${count} открытая вакансия`
    case 'few': return `${count} открытые вакансии`
    default: return `${count} открытых вакансий`
  }
})
</script>

<style scoped>
.team {
  margin-top: 28px;
  padding: 0 16px 8px;
}

.team__head {
  margin-bottom: 14px;
}

.team__label {
  display: flex;
  align-items: center;
  gap: 12px;
  width: calc(50% - 16px - 40px);
  max-width: 100%;
}

.team__kicker {
  margin: 0;
  flex-shrink: 0;
  color: var(--orange);
  font-family: var(--font-sans);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.22em;
  text-transform: uppercase;
}

.team__line {
  display: block;
  height: 1px;
  flex: 1;
  min-width: 12px;
  background: var(--section-rule);
}

.team__panel {
  --cut: clamp(36px, 10vw, 64px);
  --shape: polygon(calc(100% - 40px) 0, 100% 0, 100% 100%, 0 100%, 0 var(--cut));
  position: relative;
  isolation: isolate;
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  padding: 18px 14px;
  min-height: clamp(204px, 57vw, 390px);
  clip-path: var(--shape);
  background: var(--line);
}

.team__panel::after,
.team__photo {
  position: absolute;
  z-index: -1;
  inset: 0.5px;
  clip-path: var(--shape);
}

.team__panel::after {
  content: '';
  background: linear-gradient(0deg, rgba(0, 0, 0, 0.93), rgba(0, 0, 0, 0.48) 32%, transparent 65%);
}

.team__photo {
  width: calc(100% - 1px);
  height: calc(100% - 1px);
  object-fit: cover;
  object-position: center 36%;
  background: var(--bg);
}

.team__caption {
  display: grid;
  gap: 4px;
  color: var(--on-photo);
}

.team__name {
  font-size: clamp(16px, 4.4vw, 20px);
  line-height: 1.15;
  font-weight: 800;
  letter-spacing: -0.02em;
}

.team__count {
  font-size: 12px;
  font-weight: 500;
  color: #ded6cd;
}

.team__arrow {
  width: 22px;
  color: var(--orange);
}

.team__panel:is(:hover, :focus-visible) {
  background: var(--orange);
}

@media (prefers-reduced-motion: no-preference) {
  .team__arrow {
    transition: transform 0.2s ease;
  }

  .team__panel:is(:hover, :focus-visible) .team__arrow {
    transform: translate(4px, -4px);
  }
}
</style>
