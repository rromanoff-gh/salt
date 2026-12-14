<template>
  <main class="restaurant">
    <header class="cover">
      <div class="cover__frame">
        <img :src="cover" alt="" width="601" height="800" fetchpriority="high" />
        <div class="cover__copy">
          <span class="label">Меню</span>
          <h1>Ресторан Соль</h1>
        </div>
      </div>
      <a class="cover__link" href="https://t.me/solkzn/11621" target="_blank" rel="noopener noreferrer">
        Меню зала и коктейльная карта
        <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">
          <path d="M3 21 20 4M4 4h16v16" />
        </svg>
      </a>
      <p>Ниже — цены доставки. В зале они могут отличаться.</p>
    </header>

    <div ref="toolbar" class="toolbar" :class="{ 'is-searching': searching }" @keydown.esc="closeSearch">
      <nav ref="nav" aria-label="Категории меню">
        <a
          v-for="(group, i) in restaurantMenu"
          :key="group.id"
          :href="`#${group.id}`"
          :aria-current="active === group.id ? 'location' : undefined"
          @click="jumpTo($event, group.id)"
        >
          <span aria-hidden="true">{{ pad(i + 1) }}</span>{{ group.title }}
        </a>
      </nav>
      <div class="search">
        <input
          v-if="searching"
          ref="field"
          v-model="query"
          type="search"
          placeholder="Блюдо или ингредиент"
          aria-label="Найти блюдо или ингредиент"
          @input="showResults"
        />
        <button ref="toggle" type="button" :aria-label="searching ? 'Закрыть поиск' : 'Поиск по меню'" @click="searching ? closeSearch() : openSearch()">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">
            <path v-if="searching" d="M5 5l14 14M19 5 5 19" />
            <g v-else><circle cx="10" cy="10" r="7" /><path d="m15 15 6 6" /></g>
          </svg>
          <span v-if="!searching">Поиск</span>
        </button>
      </div>
    </div>

    <div ref="list" class="dishes">
      <p v-if="!groups.length" role="status" class="empty">
        Ничего не нашлось. Попробуйте другое название или ингредиент.
        <button type="button" @click="closeSearch">Показать всё меню</button>
      </p>
      <section v-for="group in groups" :id="group.id" :key="group.id" :aria-labelledby="`${group.id}-title`">
        <h2 :id="`${group.id}-title`" class="label">
          {{ group.title }}
          <span class="rule" aria-hidden="true" />
          <span class="meta">{{ group.id === 'breakfast' ? '11:00 — 18:00' : pad(group.dishes.length) }}</span>
        </h2>
        <ul>
          <li v-for="dish in group.dishes" :key="dish.name">
            <div>
              <h3>{{ dish.name }}</h3>
              <p v-if="dish.description">{{ dish.description }}</p>
            </div>
            <div class="price">
              {{ dish.price.toLocaleString('ru-RU') }} ₽
              <span class="meta">{{ dish.portion }}</span>
            </div>
          </li>
        </ul>
      </section>
    </div>
  </main>
</template>

<script setup lang="ts">
import { restaurantMenu } from '~/data/restaurantMenu'
import { publicUrl } from '~/utils/publicUrl'

const cover = publicUrl('/images/menu/restaurant.webp')

useHead({ title: 'Меню ресторана — СОЛЬ' })

const toolbar = ref<HTMLElement>()
const nav = ref<HTMLElement>()
const list = ref<HTMLElement>()
const field = ref<HTMLInputElement>()
const toggle = ref<HTMLButtonElement>()
const active = ref(restaurantMenu[0].id)
const searching = ref(false)
const query = ref('')

const pad = (value: number) => String(value).padStart(2, '0')
const normalize = (value: string) => value.toLowerCase().replaceAll('ё', 'е').trim()
const groups = computed(() => {
  const words = normalize(query.value).split(/\s+/)
  if (!words[0]) return restaurantMenu
  return restaurantMenu.map(group => ({
    ...group,
    dishes: group.dishes.filter(dish => {
      const text = normalize(`${group.title} ${dish.name} ${dish.description ?? ''}`)
      return words.every(word => text.includes(word))
    }),
  })).filter(group => group.dishes.length)
})

async function openSearch() {
  searching.value = true
  await nextTick()
  field.value?.focus({ preventScroll: true })
}

function closeSearch() {
  searching.value = false
  query.value = ''
  toggle.value?.focus({ preventScroll: true })
  nextTick(syncCategory)
}

function showResults() {
  list.value?.scrollIntoView({ block: 'start' })
}

async function jumpTo(event: MouseEvent, id: string) {
  if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return
  event.preventDefault()
  if (searching.value) {
    closeSearch()
    await nextTick()
  }
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches
  document.getElementById(id)?.scrollIntoView({ behavior: reduced ? 'auto' : 'smooth' })
}

function syncCategory() {
  if (!list.value || !toolbar.value || !nav.value) return
  const sections = list.value.querySelectorAll('section')
  if (!sections.length) return
  const offset = parseFloat(getComputedStyle(list.value).scrollMarginTop)
  const atEnd = Math.ceil(window.scrollY + window.innerHeight) >= document.documentElement.scrollHeight
  let current = sections[0]
  for (const section of sections) {
    if (!atEnd && section.getBoundingClientRect().top > offset + 16) break
    current = section
  }
  active.value = current.id
}

watch(active, (id) => {
  const rail = nav.value
  const link = rail?.querySelector<HTMLAnchorElement>(`[href="#${id}"]`)
  if (!rail || !link || rail.scrollWidth <= rail.clientWidth) return
  rail.scrollTo({ left: link.offsetLeft - (rail.clientWidth - link.offsetWidth) / 2 })
})

onMounted(() => {
  syncCategory()
  window.addEventListener('scroll', syncCategory, { passive: true })
  window.addEventListener('resize', syncCategory)
})
onBeforeUnmount(() => {
  window.removeEventListener('scroll', syncCategory)
  window.removeEventListener('resize', syncCategory)
})
</script>

<style scoped>
.restaurant {
  --top: calc(62px + env(safe-area-inset-top));
  --offset: calc(var(--top) + 62px);
  margin: auto;
  max-width: 760px;
  padding: calc(var(--top) + 8px) 16px 40px;
}

h1, h2, h3, p, ul { margin: 0; }

.cover__frame {
  position: relative;
  height: clamp(198px, 57vw, 320px);
  clip-path: polygon(0 40px, calc(100% - 40px) 0, 100% 0, 100% 100%, 0 100%);
  background: #191512;
}

.cover__frame img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: 50% 46%;
}

.cover__copy {
  position: absolute;
  inset: 0;
  display: flex;
  flex-direction: column;
  justify-content: flex-end;
  align-items: flex-start;
  gap: 5px;
  padding: 18px;
  background: linear-gradient(0deg, #090705df, transparent 58%);
  color: var(--on-photo);
}

.label {
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 12px;
  font-weight: 700;
  letter-spacing: .22em;
  text-transform: uppercase;
  color: var(--orange);
}

.cover__copy .label { color: var(--orange); font-size: 10px; }
h1 { font-size: clamp(23px, 6vw, 30px); font-weight: 800; line-height: 1.15; letter-spacing: -.03em; }

.cover__link {
  display: flex;
  justify-content: space-between;
  align-items: center;
  min-height: 44px;
  gap: 8px;
  font-size: 13px;
  font-weight: 700;
}

.cover__link svg, .cover__link:hover, .empty button { color: var(--orange); }
.cover p { font-size: 11px; line-height: 1.5; color: var(--meta); margin: -4px 0 12px; }

.toolbar {
  position: sticky;
  top: var(--top);
  z-index: 2;
  display: flex;
  background: var(--bg);
  border-bottom: 1px solid var(--divider);
}

nav {
  position: relative;
  display: flex;
  flex: 1;
  overflow-x: auto;
  scrollbar-width: none;
  gap: 22px;
  padding-right: 18px;
  mask-image: linear-gradient(to right, black calc(100% - 16px), transparent);
}

nav::-webkit-scrollbar { display: none; }
nav a, .search button {
  display: flex;
  flex-shrink: 0;
  align-items: center;
  gap: 10px;
  min-height: 46px;
  font-size: 13px;
  font-weight: 650;
  color: var(--meta);
}

nav a:hover, nav a[aria-current], .search button { color: var(--orange); }
nav a[aria-current] { box-shadow: inset 0 -2px currentColor; }
nav a span, .search button span, .is-searching nav { display: none; }

.search { display: flex; min-width: 0; }
.search button { width: 40px; justify-content: center; }
.is-searching .search { flex: 1; }
.search input {
  flex: 1;
  width: 0;
  min-width: 0;
  padding: 0;
  color: var(--text);
  background: transparent;
  border: none;
  outline: none;
  font: 500 16px var(--font-sans);
}
.search:focus-within { box-shadow: inset 0 -1px var(--orange); }

.dishes, section { scroll-margin-top: var(--offset); }
.dishes { padding-top: 24px; }
section + section { margin-top: 36px; }
.rule { flex: 1; height: 1px; background: var(--section-rule); }
.meta { color: var(--meta); font: 400 11px var(--font-mono); letter-spacing: .03em; }

ul { list-style: none; padding: 0; }
li {
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto;
  gap: 14px;
  padding: 17px 0;
  border-bottom: 1px solid var(--divider);
}

h3 { font-size: 16px; font-weight: 700; letter-spacing: -.02em; line-height: 1.3; }
li p, .empty { margin-top: 5px; font-size: 13px; color: var(--meta); line-height: 1.5; }
.price { font-size: 15px; line-height: 1.4; font-weight: 700; text-align: right; white-space: nowrap; font-variant-numeric: tabular-nums; }
.price .meta { display: block; margin-top: 6px; }
.empty button { display: block; min-height: 44px; }

@media (prefers-reduced-motion: no-preference) {
  nav { scroll-behavior: smooth; }
  nav a, .cover__link { transition: color .2s; }
}

@media (min-width: 940px) {
  .restaurant {
    --offset: calc(var(--top) + 26px);
    max-width: 1220px;
    padding: var(--offset) 32px 52px;
    display: grid;
    grid-template-columns: 32% 18% minmax(0, 1fr);
    align-items: start;
    gap: clamp(28px, 3.8vw, 54px);
  }

  .cover, .toolbar { position: sticky; top: var(--offset); }
  .cover__frame { height: clamp(260px, 53svh, 500px); }
  .cover__copy { padding: 24px; }
  .cover p { margin-top: 0; }
  .toolbar { flex-direction: column-reverse; border: none; background: none; }
  .toolbar nav {
    display: flex;
    flex: none;
    flex-direction: column;
    padding: 0;
    mask-image: none;
    gap: 0;
    max-height: calc(100svh - var(--offset) - 84px);
    overflow-y: auto;
  }
  nav a { min-height: clamp(36px, 5svh, 48px); font-size: 14px; }
  nav a span { display: block; font: 400 10px var(--font-mono); }
  nav a[aria-current] { box-shadow: none; }
  nav a[aria-current]::after { content: ''; height: 1px; flex: 1; background: var(--section-rule); }
  .toolbar .search { flex: none; border-bottom: 1px solid var(--divider); margin-bottom: 8px; }
  .search button { width: auto; justify-content: flex-start; }
  .search button span { display: block; }
  .search input { font-size: 13px; }
  .dishes { padding: 0; }
  li { padding: 20px 0; gap: 24px; }
  h3 { font-size: 17px; }
  .price { font-size: 16px; }
}
</style>
