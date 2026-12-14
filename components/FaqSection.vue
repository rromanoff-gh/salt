<template>
  <section id="faq" class="faq" aria-labelledby="faq-title">
    <header class="faq__head">
      <div class="faq__label" data-pin="faq" data-pin-hide="faq">
        <h2 id="faq-title" class="faq__title">FAQ</h2>
        <span class="faq__line" aria-hidden="true" />
        <span class="faq__meta">{{ pad(items.length) }}</span>
      </div>
    </header>

    <form v-if="searchable" class="faq__search" role="search" @submit.prevent="step(1)">
      <input
        v-model="query"
        class="faq__search-input"
        type="search"
        placeholder="Поиск"
        aria-label="Поиск по FAQ"
        autocomplete="off"
        enterkeyhint="search"
        @keydown.esc="query = ''"
      >
      <span v-if="needle" class="faq__search-count">{{ total ? `${active + 1} из ${total}` : 'нет' }}</span>
      <button type="button" class="faq__step" aria-label="Предыдущее вхождение" :disabled="!total" @click="step(-1)">↑</button>
      <button type="submit" class="faq__step" aria-label="Следующее вхождение" :disabled="!total">↓</button>
    </form>

    <div ref="clip" class="faq__list" :class="{ 'is-teaser': more }">
      <article
        v-for="row in rows"
        :key="row.item.id"
        class="faq__item"
        :ref="row.index === 0 ? setLead : undefined"
      >
        <span class="faq__index">{{ pad(row.index + 1) }}</span>
        <div class="faq__body">
          <h3 class="faq__question"><template v-for="(part, pi) in row.question" :key="`q${pi}`"><mark v-if="part.hit" :ref="bindHit(part.n)" class="faq__hit" :class="{ 'is-active': part.n === active }">{{ part.text }}</mark><template v-else>{{ part.text }}</template></template></h3>
          <p class="faq__answer"><template v-for="(part, pi) in row.answer" :key="`a${pi}`"><mark v-if="part.hit" :ref="bindHit(part.n)" class="faq__hit" :class="{ 'is-active': part.n === active }">{{ part.text }}</mark><template v-else>{{ part.text }}</template></template></p>
        </div>
      </article>
    </div>

    <p v-if="searchable && needle && !total" class="faq__empty">Нет вхождений</p>

    <NuxtLink v-if="more" class="faq__more" to="/faq"><span class="faq__ellipsis">…</span>Больше в разделе FAQ</NuxtLink>
  </section>
</template>

<script setup lang="ts">
import type { FaqItem } from '~/composables/useSiteData'

const props = withDefaults(defineProps<{
  items: FaqItem[]
  more?: boolean
  searchable?: boolean
}>(), {
  more: false,
  searchable: false,
})

type Part = { text: string; hit: boolean; n: number }

const query = ref('')
const active = ref(0)
const clip = ref<HTMLElement | null>(null)
const leadEl = ref<HTMLElement | null>(null)
const hitEls = new Map<number, HTMLElement>()

const needle = computed(() => query.value.trim().toLocaleLowerCase('ru'))
const shown = computed(() => (props.more ? props.items.slice(0, 1) : props.items))

const rows = computed(() => {
  const q = needle.value
  const source = shown.value
    .map((item, index) => ({ item, index }))
    .filter(({ item }) => !q
      || item.question.toLocaleLowerCase('ru').includes(q)
      || item.answer.toLocaleLowerCase('ru').includes(q))
  const counter = { n: 0 }
  return source.map(({ item, index }) => ({
    item,
    index,
    question: tokenize(item.question, q, counter),
    answer: tokenize(item.answer, q, counter),
  }))
})

const total = computed(() => {
  let n = 0
  for (const row of rows.value) {
    n += row.question.filter(part => part.hit).length
    n += row.answer.filter(part => part.hit).length
  }
  return n
})

function tokenize(text: string, needle: string, counter: { n: number }): Part[] {
  if (!needle) return [{ text, hit: false, n: -1 }]
  const lower = text.toLocaleLowerCase('ru')
  const out: Part[] = []
  let i = 0
  while (i < text.length) {
    const at = lower.indexOf(needle, i)
    if (at < 0) {
      out.push({ text: text.slice(i), hit: false, n: -1 })
      break
    }
    if (at > i) out.push({ text: text.slice(i, at), hit: false, n: -1 })
    out.push({ text: text.slice(at, at + needle.length), hit: true, n: counter.n++ })
    i = at + needle.length
  }
  return out.length ? out : [{ text, hit: false, n: -1 }]
}

function pad(n: number) {
  return String(n).padStart(2, '0')
}

function setLead(el: Element | null) {
  leadEl.value = el instanceof HTMLElement ? el : null
}

function bindHit(n: number) {
  return (el: Element | null) => {
    if (el instanceof HTMLElement) hitEls.set(n, el)
    else hitEls.delete(n)
  }
}

function measure() {
  const list = clip.value
  const lead = leadEl.value
  if (!props.more || !list || !lead) return
  const half = Math.round(lead.scrollHeight / 2)
  list.style.maxHeight = 'none'
  list.style.height = `${half}px`
}

function step(dir: number) {
  if (!total.value) return
  active.value = (active.value + dir + total.value) % total.value
  reveal()
}

async function reveal() {
  if (!needle.value || !total.value) return
  await nextTick()
  hitEls.get(active.value)?.scrollIntoView({ block: 'nearest', behavior: 'smooth' })
}

watch(needle, () => {
  active.value = 0
  hitEls.clear()
  reveal()
})

watch(total, (count) => {
  if (active.value >= count) active.value = 0
})

let observer: ResizeObserver | null = null

onMounted(() => {
  if (!props.more) return
  measure()
  observer = new ResizeObserver(measure)
  if (leadEl.value) observer.observe(leadEl.value)
})

onBeforeUnmount(() => observer?.disconnect())
</script>

<style scoped>
.faq {
  padding: 20px 16px 4px;
}

.faq__head {
  margin-bottom: 12px;
}

.faq__label {
  display: flex;
  align-items: center;
  gap: 12px;
  width: calc(50% - 16px - 40px);
  max-width: 100%;
}

.faq__title {
  margin: 0;
  flex-shrink: 0;
  color: var(--orange);
  font-family: var(--font-sans);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.22em;
  text-transform: uppercase;
}

.faq__line {
  display: block;
  height: 1px;
  flex: 1;
  min-width: 12px;
  background: var(--section-rule);
}

.faq__meta {
  flex-shrink: 0;
  font-family: var(--font-sans);
  font-size: 12px;
  font-weight: 500;
  letter-spacing: 0.08em;
  color: var(--meta);
}

.faq__search {
  display: flex;
  align-items: center;
  gap: 6px;
  margin-bottom: 12px;
  padding: 6px 8px 6px 12px;
  background: var(--bg-card);
  box-shadow: 0 0 0 1px var(--card-edge);
}

.faq__search-input {
  flex: 1;
  min-width: 0;
  border: 0;
  padding: 6px 0;
  background: transparent;
  color: var(--text);
  font: inherit;
  font-size: 14px;
  outline: none;
}

.faq__search-input::placeholder {
  color: var(--text-dim);
}

.faq__search-input::-webkit-search-cancel-button {
  cursor: pointer;
}

.faq__search-count {
  flex-shrink: 0;
  font-family: var(--font-mono);
  font-size: 11px;
  letter-spacing: 0.04em;
  color: var(--text-muted);
  white-space: nowrap;
}

.faq__step {
  flex-shrink: 0;
  width: 28px;
  height: 28px;
  color: var(--orange);
  font-size: 14px;
  line-height: 1;
}

.faq__step:disabled {
  opacity: 0.3;
  cursor: default;
}

.faq__list {
  display: grid;
  gap: 8px;
}

.faq__list.is-teaser {
  overflow: hidden;
  max-height: 78px;
  -webkit-mask-image: linear-gradient(#000 calc(100% - 22px), transparent);
  mask-image: linear-gradient(#000 calc(100% - 22px), transparent);
}

.faq__item {
  display: grid;
  grid-template-columns: 28px 1fr;
  gap: 8px;
  padding: 10px 12px;
  background: var(--bg-card);
  box-shadow: 0 0 0 1px var(--card-edge);
}

.faq__index {
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.08em;
  color: var(--orange);
  padding-top: 2px;
}

.faq__question {
  margin: 0;
  font-size: 13px;
  line-height: 1.25;
  font-weight: 700;
}

.faq__answer {
  margin: 4px 0 0;
  font-size: 12px;
  line-height: 1.35;
  color: var(--text-muted);
}

.faq__hit {
  background: rgba(255, 107, 22, 0.32);
  color: inherit;
}

.faq__hit.is-active {
  background: var(--orange);
  color: #140800;
}

.faq__empty {
  margin: 10px 0 0;
  font-size: 12px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--text-dim);
}

.faq__more {
  display: flex;
  justify-content: flex-end;
  align-items: baseline;
  gap: 0;
  width: 100%;
  margin-top: 8px;
  font-family: var(--font-sans);
  font-size: 12px;
  font-weight: 600;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--orange);
}

.faq__ellipsis {
  letter-spacing: 0;
  color: currentColor;
}

.faq__more:hover {
  color: var(--orange-hot);
}
</style>
