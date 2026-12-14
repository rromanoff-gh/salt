<template>
  <article class="event-card">
    <div class="event-card__thumb">
      <img :src="event.image" :alt="event.title" loading="lazy" />
    </div>

    <div class="event-card__body">
      <h3 class="event-card__title">{{ event.title }}</h3>
      <p class="event-card__meta">
        <span>{{ event.date }}</span>
        <span class="event-card__dot">•</span>
        <span>{{ event.time }}</span>
      </p>
      <div class="event-card__row">
        <span class="event-card__price">{{ event.price }}</span>
        <a
          :href="event.href"
          class="event-card__btn"
          target="_blank"
          rel="noopener noreferrer"
          aria-label="Купить билеты"
        >
          <svg class="event-card__cart" viewBox="0 0 24 24" aria-hidden="true">
            <path
              fill="none"
              stroke="currentColor"
              stroke-width="1.5"
              stroke-linecap="square"
              stroke-linejoin="miter"
              d="M3.5 5.5h2.2l1.1 11h11.4l1.6-8.2H7.2"
            />
            <circle cx="9.2" cy="19.2" r="1.15" fill="currentColor" />
            <circle cx="16.4" cy="19.2" r="1.15" fill="currentColor" />
          </svg>
        </a>
      </div>
    </div>
  </article>
</template>

<script setup lang="ts">
import type { EventItem } from '~/composables/useSiteData'

defineProps<{
  event: EventItem
}>()
</script>

<style scoped>
.event-card {
  position: relative;
  display: grid;
  grid-template-columns: 86px 1fr;
  gap: 14px;
  padding: 12px;
  background: var(--bg-card);
  border-radius: 0;
  box-shadow: 0 0 0 1px var(--card-edge);
}

.event-card__thumb {
  width: 86px;
  height: 86px;
  border-radius: 0;
  overflow: hidden;
  box-shadow: 0 0 0 1px rgba(249, 217, 0, 0.4);
}

.event-card__thumb img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.event-card__body {
  display: flex;
  flex-direction: column;
  min-width: 0;
  padding-top: 2px;
}

.event-card__title {
  margin: 0;
  font-size: 14px;
  line-height: 1.25;
  font-weight: 700;
  letter-spacing: 0.01em;
}

.event-card__meta {
  margin: 6px 0 0;
  font-family: var(--font-mono);
  font-size: 11px;
  color: var(--text-muted);
  letter-spacing: 0.04em;
}

.event-card__dot {
  margin: 0 4px;
  color: var(--tc-dim, var(--orange-dim));
}

.event-card__row {
  margin-top: auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  padding-top: 10px;
}

.event-card__price {
  font-family: var(--font-mono);
  font-size: 12px;
  color: var(--tc, var(--orange));
  letter-spacing: 0.04em;
  text-shadow: 0 0 12px var(--tc-glow, var(--orange-glow));
}

.event-card__btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 36px;
  height: 36px;
  padding: 0;
  border: none;
  background: none;
  color: var(--tc, var(--orange));
  box-shadow: none;
  transition: color 0.2s ease, opacity 0.2s ease;
}

.event-card__cart {
  width: 22px;
  height: 22px;
  display: block;
}

.event-card__btn:hover {
  color: var(--tc, var(--orange));
  opacity: 0.9;
}
</style>
