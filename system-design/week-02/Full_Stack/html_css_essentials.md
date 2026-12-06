# HTML & CSS Fundamentals

## 1. Semantic HTML
Semantic HTML uses meaningful elements to describe content and structure. It improves accessibility, maintainability, and search engine understanding.
- `<header>`, `<nav>`, `<main>`, `<footer>`: page structure.
- `<section>`: related content; `<article>`: independent content.
- `<button>`: actions; `<a>`: navigation; `<div>` and `<span>`: generic containers.

## 2. CSS Box Model
Every element's box consists of **content → padding → border → margin**.
- Padding: internal spacing; margin: external spacing.
- `content-box`: declared width excludes padding and border.
- `border-box`: declared width includes padding and border (margin is excluded).
- Example: width 200px, padding 20px, border 5px on each side → 250px border-box width with `content-box`, or 200px with `border-box`.

```css
*, *::before, *::after { box-sizing: border-box; }
```

## 3. Flexbox and Grid
| Flexbox | Grid |
| --- | --- |
| One-dimensional: row or column | Two-dimensional: rows and columns |
| `justify-content`: main axis | `grid-template-columns`: column sizes |
| `align-items`: cross axis | `grid-template-rows`: row sizes |
| `flex-wrap`: allows wrapping | `grid-column`: item placement/span |
| Navbar, buttons, component alignment | Dashboards, galleries, page layouts |

```css
.nav { display: flex; justify-content: space-between; align-items: center; gap: 1rem; }
.cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 200px), 1fr)); gap: 1rem; }
```

## 4. CSS Specificity
Specificity resolves competing matching selectors after higher cascade priorities are considered.
- Normal author styles in the same cascade layer: inline > ID > class/attribute/pseudo-class > element/pseudo-element > universal.
- `#main .card p` has selector specificity `(1, 1, 1)` (IDs, classes, elements).
- When other cascade priorities and specificity are equal, the later declaration wins.
- `!important` changes cascade priority, not specificity. Prefer reusable class selectors.

## 5. Responsive Layout
Responsive design adapts content to available screen space. Use the viewport meta tag, flexible units (`%`, `rem`, `fr`), Flexbox/Grid, and content-driven breakpoints.

```html
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

```css
.layout { display: grid; grid-template-columns: 1fr; }
@media (min-width: 768px) { .layout { grid-template-columns: repeat(2, 1fr); } }
@media (min-width: 1024px) { .layout { grid-template-columns: repeat(3, 1fr); } }
img { max-width: 100%; height: auto; }
```

Mobile-first uses small-screen defaults and `min-width` queries. Breakpoints above are examples, not mandatory device standards.

## 6. Accessibility (A11y)
Build websites that everyone can perceive, operate, understand, and use with assistive technologies. WCAG principles: **POUR — Perceivable, Operable, Understandable, Robust**.
- Use semantic HTML, logical headings, descriptive links, and visible form labels.
- Provide meaningful image `alt` text; use `alt=""` for decorative images.
- Support keyboard navigation and visible focus; avoid conveying meaning through colour alone.
- WCAG AA text contrast: 4.5:1 for normal text, 3:1 for large text.
- Prefer native HTML; use ARIA only when needed (e.g., `aria-label` for icon-only buttons).
- Test keyboard navigation, zoom, responsive layouts, screen readers, and Lighthouse; automated audits alone are insufficient.

**Takeaway:** HTML provides meaning, CSS provides styling and layout, responsive design adapts to screen sizes, and accessibility makes the interface usable for everyone.
