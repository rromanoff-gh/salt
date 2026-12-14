# ТЗ для Nano Banana. High-tech главная

К генерации приложить:
1. `brief/logo-sol.png` — знак «СОЛЬ» (полукруг, круг, треугольник, полукруг). В шапке как есть, не перерисовывать.
2. Референсы стиля из фида — цвет, материалы, свет, детали интерфейса. Структура экрана из этого ТЗ, не из референсов.

На стол: мобиль (два кадра 9:16, склеить) + десктоп (один кадр 16:9, первый экран). Та же карта блоков. Не хедер-арт и не PCB-коллаж.

Стиль общий: high-tech / футуризм. Акцент на красоте UI: тонкие линии, стекло, металл, микро-детали, чёткая иерархия, воздух. Не киберпанк-неон, не фиолетовый градиент, не еда, не лица, не цены, не «забронировать». Текст только из списка, по-русски, без опечаток.

## Промпт 1. Верх

```
Use the attached style photos as the only visual language: materials, light, color, micro-details of a high-tech UI. Do not copy layouts from the style photos.

The attached logo must sit in the header exactly as provided: four white geometric shapes (semicircle, circle, triangle, semicircle). Do not redraw the logo. Do not add letters next to it.

Create the TOP half of a mobile website screen, 9:16, no phone bezel. Futuristic high-tech interface. Deep dark field. Glass panels, hairline borders, subtle specular highlights, precise typography. Beautiful UI craft: spacing, alignment, thin separators, soft depth without heavy shadows. Premium product-UI feel, not a nightclub flyer, not neon cyberpunk.

Top to bottom, Russian labels exactly, nothing else:
1. Logo, small, centered.
2. Full-width banner panel. Label inside: Wi‑Fi
3. Section title: Меню
   Three stacked cards with hairline frames:
   Ресторан
   Двор
   Бар Марат
4. Section title: Афиша
   Three equal buttons in one row:
   Telegram
   Instagram
   Билеты

Keep every label exact. No extra words, no English translations, no food photos, no maps.
```

## Промпт 2. Низ

Логотип не прикреплять. Те же референсы стиля.

```
Continue the same mobile website screen from the previous frame. Same high-tech visual language as the attached style photos: materials, light, glass, metal, micro-details. 9:16, no phone bezel, no logo. Seamless continuation of the same dark UI.

Top to bottom, Russian labels exactly, nothing else:
1. Section title: Аренда
   Two stacked cards:
   Штабик
   Все залы
2. Full-width row button: Команда
3. Full-width row button: Фотоархив
4. Footer, small type, two lines:
   Профсоюзная, 22
   258-62-82

Exact labels only. No map, no social icons, no prices, no word «контакты».
```

## Промпт 3. Десктоп, первый экран

Логотип + те же референсы стиля. Один кадр 16:9 — то, что видно без скролла.

```
Use the attached style photos as the only visual language: materials, light, color, micro-details of a high-tech UI. Do not copy layouts from the style photos. Do not make a PCB art board, crystal sculpture, or poster collage.

The attached logo must sit in the header exactly as provided: four white geometric shapes (semicircle, circle, triangle, semicircle). Do not redraw the logo. Do not add letters next to it.

Create a DESKTOP website first viewport, 16:9, browser content only, no browser chrome. Wide layout. Futuristic high-tech interface. Deep dark field. Glass panels, hairline borders, subtle specular highlights, precise typography. Beautiful UI craft. Same product as the mobile screens, not a different concept.

Layout, Russian labels exactly, nothing else:
1. Top bar: logo left; small Wi‑Fi chip/button right with label Wi‑Fi
2. Section title: Меню
   Three equal cards in one horizontal row:
   Ресторан
   Двор
   Бар Марат
3. Section title: Афиша
   Three equal buttons in one row:
   Telegram
   Instagram
   Билеты
4. Bottom of the first viewport: section title Аренда and the start of a horizontal carousel with two cards visible:
   Штабик
   Все залы
   Small carousel dots under the cards.

Keep every label exact. No «акции», no separate «контакты» button, no crystal cavern logo, no screws, no food photos.
```

Если текст поехал, допиши в конец любого промпта:

```
Each listed label appears exactly once. No new words. Fix typography first, style second.
```
