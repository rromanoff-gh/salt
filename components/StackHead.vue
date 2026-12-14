<template>
  <header
    class="stack-head"
    :style="{ '--stack-i': String(index) }"
    :aria-labelledby="titleId"
  >
    <div class="stack-head__row">
      <div class="stack-head__label">
        <h2 :id="titleId" class="stack-head__title">{{ title }}</h2>
        <span v-if="line" class="stack-head__line" aria-hidden="true" />
        <span v-if="meta" class="stack-head__meta">{{ meta }}</span>
      </div>
      <div v-if="$slots.aside" class="stack-head__aside">
        <slot name="aside" />
      </div>
    </div>
    <p v-if="sub" class="stack-head__sub">{{ sub }}</p>
  </header>
</template>

<script setup lang="ts">
const props = withDefaults(
  defineProps<{
    title: string
    index: number
    meta?: string
    sub?: string
    line?: boolean
  }>(),
  {
    line: true,
  },
)

const titleId = computed(() => `stack-title-${props.index}`)
</script>

<style scoped>
.stack-head {
  --stack-row: 36px;
  position: sticky;
  top: calc(var(--stack-i) * var(--stack-row));
  z-index: calc(30 + var(--stack-i));
  margin: 0;
  padding: 8px 16px 6px;
  scroll-margin-top: calc(var(--stack-i) * var(--stack-row));
  background: linear-gradient(
    180deg,
    color-mix(in srgb, var(--bg) 97%, transparent) 0%,
    color-mix(in srgb, var(--bg) 92%, transparent) 70%,
    color-mix(in srgb, var(--bg) 78%, transparent) 100%
  );
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
}

.stack-head__row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  min-height: 22px;
}

.stack-head__label {
  display: flex;
  align-items: center;
  gap: 12px;
  min-width: 0;
  flex: 1;
  max-width: calc(50% - 8px);
}

.stack-head__title {
  margin: 0;
  flex-shrink: 0;
  color: var(--orange);
  font-family: var(--font-sans);
  font-size: 12px;
  font-weight: 700;
  letter-spacing: 0.22em;
  text-transform: uppercase;
}

.stack-head__line {
  display: block;
  height: 1px;
  flex: 1;
  min-width: 12px;
  background: var(--section-rule);
}

.stack-head__meta {
  flex-shrink: 0;
  font-family: var(--font-sans);
  font-size: 12px;
  font-weight: 500;
  letter-spacing: 0.08em;
  color: var(--meta);
}

.stack-head__aside {
  flex-shrink: 0;
  display: flex;
  align-items: center;
}

.stack-head__sub {
  margin: 6px 0 0;
  font-family: var(--font-sans);
  font-size: 10px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--text-dim);
}
</style>
