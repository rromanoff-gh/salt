<template>
  <section id="afisha" class="events" aria-labelledby="events-title">
    <header class="events__head">
      <div class="events__label" data-pin="afisha" data-pin-hide="afisha">
        <h2 id="events-title" class="events__title">Афиша</h2>
        <span class="events__line" aria-hidden="true" />
        <span class="events__meta">{{ pad(events.length) }}</span>
      </div>
      <p class="events__sub">TicketsCloud</p>
    </header>

    <div class="events__list">
      <EventCard v-for="event in events" :key="event.id" :event="event" />
    </div>

    <a class="events__tickets" href="https://ticketscloud.ru" target="_blank" rel="noopener noreferrer">
      Купить билеты
    </a>
  </section>
</template>

<script setup lang="ts">
import type { EventItem } from '~/composables/useSiteData'

defineProps<{
  events: EventItem[]
}>()

function pad(n: number) {
  return String(n).padStart(2, '0')
}
</script>

<style scoped>
.events {
  --tc: #f9d900;
  --tc-dim: rgba(249, 217, 0, 0.55);
  --tc-glow: rgba(249, 217, 0, 0.35);
  --card-edge: rgba(249, 217, 0, 0.22);
  padding: 28px 16px 8px;
}

:root[data-theme='light'] .events {
  --tc: #6a5c00;
  --tc-dim: rgba(106, 92, 0, 0.55);
  --tc-glow: transparent;
  --card-edge: rgba(106, 92, 0, 0.28);
}

.events__head {
  margin-bottom: 18px;
}

.events__label {
  display: flex;
  align-items: center;
  gap: 12px;
  width: calc(50% - 16px - 40px);
  max-width: 100%;
}

.events__title {
  margin: 0;
  flex-shrink: 0;
  color: var(--orange);
  font-family: var(--font-sans);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.22em;
  text-transform: uppercase;
}

.events__line {
  display: block;
  height: 1px;
  flex: 1;
  min-width: 12px;
  background: var(--section-rule);
}

.events__meta {
  flex-shrink: 0;
  font-family: var(--font-sans);
  font-size: 12px;
  font-weight: 500;
  letter-spacing: 0.08em;
  color: var(--meta);
}

.events__sub {
  margin: 10px 0 0;
  font-family: var(--font-sans);
  font-size: 10px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--tc);
}

.events__list {
  display: grid;
  gap: 12px;
}

.events__tickets {
  display: flex;
  justify-content: center;
  margin-top: 14px;
  font-family: var(--font-sans);
  font-size: 12px;
  font-weight: 600;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: var(--tc);
}

.events__tickets:hover {
  opacity: 0.75;
}
</style>
