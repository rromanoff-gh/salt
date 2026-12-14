<template>
  <main class="home">
    <div class="home__hero-lock">
      <HeroSection />
    </div>

    <div class="home__body">
      <MenuCarousel :slides="menuSlides" />
      <EventsSection :events="events" />
      <TelegramSection />
      <MenuCarousel
        :slides="rentalSlides"
        pin="rent"
        label="Аренда"
        caption="Аренда"
        :overlap="false"
      />
      <TeamSection />
      <FaqSection :items="faq" more />

      <footer id="contacts" class="home__footer" data-pin="contacts">
        <nav class="home__social" aria-label="Соцсети">
          <a class="home__social-link" href="https://t.me/solkzn" target="_blank" rel="noopener noreferrer">
            <svg class="home__social-icon" viewBox="0 0 24 24" aria-hidden="true">
              <path
                fill="currentColor"
                d="M21.5 3.6 2.9 11.2c-1.3.5-1.3 1.2-.2 1.5l4.8 1.5 1.8 5.6c.2.7.1 1 .8 1 .5 0 .8-.2 1.1-.6l2.7-2.6 5.1 3.8c.9.5 1.6.2 1.8-.9L22.9 4.9c.3-1.3-.5-1.9-1.4-1.3ZM9.1 13.7l-3.8-1.2 12.9-5.2-10.6 6.4.2.1.5 4.4.1-3.5 2.1-1.9 3.9 2.9-5.3-2Z"
              />
            </svg>
            <span>Telegram</span>
          </a>
          <a class="home__social-link" href="https://www.instagram.com/solkzn/" target="_blank" rel="noopener noreferrer">
            <svg class="home__social-icon" viewBox="0 0 24 24" fill="none" aria-hidden="true">
              <rect x="3.5" y="3.5" width="17" height="17" rx="4.5" stroke="currentColor" stroke-width="1.5" />
              <circle cx="12" cy="12" r="4" stroke="currentColor" stroke-width="1.5" />
              <circle cx="17.2" cy="6.8" r="1.1" fill="currentColor" />
            </svg>
            <span>Instagram</span>
          </a>
        </nav>
        <p class="home__footer-line">Профсоюзная, 22</p>
        <a class="home__footer-line" href="tel:+78432586282">258-62-82</a>
      </footer>
    </div>
  </main>
</template>

<script setup lang="ts">
import TeamSection from '~/components/TeamSection.vue'

const { menuSlides, rentalSlides, events, faq } = useSiteData()
</script>

<style scoped>
.home {
  width: 100%;
  max-width: 100%;
}

.home__hero-lock {
  position: relative;
  z-index: 1;
  padding-bottom: 200px;
  overflow: hidden;
}

.home__body {
  position: relative;
  z-index: 2;
  margin-top: -200px;
  width: 100%;
  max-width: 100%;
}

@supports (animation-timeline: scroll()) {
  .home__hero-lock {
    padding-bottom: 0;
  }

  .home__body {
    margin-top: 0;
  }
}

@media (min-width: 940px) {
  .home__body {
    max-width: 972px;
    margin-left: auto;
    margin-right: auto;
  }
}

.home__footer {
  margin-top: 28px;
  padding: 8px 16px 24px;
  text-align: center;
}

.home__social {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 8px;
  max-width: 280px;
  margin: 0 auto 18px;
}

.home__social-link {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 4px 6px;
  color: var(--orange);
  font-family: var(--font-sans);
  font-size: 9px;
  font-weight: 600;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  line-height: 1.25;
}

.home__social-icon {
  width: 22px;
  height: 22px;
  display: block;
}

.home__social-link:hover {
  color: var(--orange-hot);
}

.home__footer-line {
  margin: 0;
  display: block;
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--text-dim);
}

.home__footer-line + .home__footer-line {
  margin-top: 6px;
  color: var(--text-muted);
}
</style>
