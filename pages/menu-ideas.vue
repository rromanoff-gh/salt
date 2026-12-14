<template>
  <main class="ideas">
    <h1 class="ideas__h">Варианты блока меню</h1>
    <p class="ideas__lead">
      Три пункта: Ресторан Соль, Двор, Бар Марат. Размер карточки как на главной, свайп в сторону.
      1–9 сильнее текущего. 10 — как сейчас.
    </p>

    <section v-for="item in variants" :key="item.id" class="ideas__block">
      <h2 class="ideas__title">{{ item.id }}. {{ item.title }}</h2>
      <div class="ideas__phone">
        <MenuIdeaCarousel :slides="menuSlides" :variant="item.id" />
      </div>
    </section>
  </main>
</template>

<script setup lang="ts">
const { menuSlides } = useSiteData()

const variants = [
  { id: 1, title: 'Кино: фото открыто, мелкое имя' },
  { id: 2, title: 'Афиша: огромное слово на кадре' },
  { id: 3, title: 'Плашка снизу, как подпись к фото' },
  { id: 4, title: 'Раскол: текст слева, фото справа' },
  { id: 5, title: 'Билет: номер, линия, меню' },
  { id: 6, title: 'Имя в центре, вразрядку' },
  { id: 7, title: 'Водяной знак 01 / 02 / 03' },
  { id: 8, title: 'Вертикальная подпись сбоку' },
  { id: 9, title: 'Стеклянная полоса снизу' },
  { id: 10, title: 'Текущий главной (слабее всех)' },
]
</script>

<style scoped>
.ideas {
  padding: calc(88px + env(safe-area-inset-top)) 16px 40px;
}

.ideas__h {
  margin: 0;
  font-size: 22px;
  font-weight: 800;
}

.ideas__lead {
  margin: 10px 0 28px;
  color: var(--text-muted);
  font-size: 14px;
  line-height: 1.45;
}

.ideas__block {
  margin-bottom: 36px;
}

.ideas__title {
  margin: 0 0 12px;
  font-size: 14px;
  font-weight: 600;
  letter-spacing: 0.04em;
  color: var(--orange-hot);
}

.ideas__phone {
  max-width: 390px;
}
</style>
