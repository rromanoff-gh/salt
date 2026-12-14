/** Закрепляет заголовок, когда его слот доходит до offset. Слот остаётся в потоке. */
export function usePinHead(
  offset: number | (() => number) = 0,
  hooks?: { onPin?: () => void; onUnpin?: () => void },
) {
  const slot = ref<HTMLElement | null>(null)
  const pinned = ref(false)
  let raf = 0

  function currentOffset() {
    return typeof offset === 'function' ? offset() : offset
  }

  function measure() {
    raf = 0
    const el = slot.value
    if (!el) return
    const should = el.getBoundingClientRect().top <= currentOffset() + 0.5
    if (should && !pinned.value) hooks?.onPin?.()
    if (!should && pinned.value) hooks?.onUnpin?.()
    pinned.value = should
  }

  function onScroll() {
    if (raf) return
    raf = requestAnimationFrame(measure)
  }

  function onResize() {
    if (pinned.value) {
      hooks?.onUnpin?.()
      pinned.value = false
    }
    onScroll()
  }

  onMounted(() => {
    measure()
    window.addEventListener('scroll', onScroll, { passive: true })
    window.addEventListener('resize', onResize)
  })

  onBeforeUnmount(() => {
    window.removeEventListener('scroll', onScroll)
    window.removeEventListener('resize', onResize)
    if (raf) cancelAnimationFrame(raf)
  })

  return { slot, pinned }
}

export function pinRowOffset() {
  const raw = getComputedStyle(document.documentElement).getPropertyValue('--pin-row')
  const n = parseFloat(raw)
  return Number.isFinite(n) ? n : 36
}
