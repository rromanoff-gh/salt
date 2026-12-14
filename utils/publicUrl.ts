declare const __SALT_BASE__: string

export function publicUrl(path: string) {
  if (!path.startsWith('/')) return path
  const viteBase = import.meta.env.BASE_URL || '/'
  // В статическом Storybook CSS-маски иначе ищутся относительно _nuxt/*.css.
  if (viteBase === '.' || viteBase === './') {
    const relative = `./${path.slice(1)}`
    return typeof document === 'undefined' ? relative : new URL(relative, document.baseURI).href
  }
  const configured = typeof __SALT_BASE__ === 'string' && __SALT_BASE__ ? __SALT_BASE__ : viteBase
  const prefix = configured.endsWith('/') ? configured : `${configured}/`
  return `${prefix}${path.slice(1)}`
}
