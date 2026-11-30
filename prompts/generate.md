You are a front-end developer. Re-create the web page shown in the screenshot as a single, self-contained HTML file.
The screenshot was taken in a browser window 1280 px wide. Blue rectangles in the screenshot are image placeholders.

Hard technical constraints (the page will be analysed by a formal CSS 2.1 layout verifier that supports only this fragment):
- One HTML file with a single `<style>` element in `<head>`. No JavaScript, no external resources, no web fonts (use `font-family: Arial, sans-serif` or `Georgia, serif`).
- Units: only `px` and `%`. No `em`, `rem`, `vh`, `vw`, `calc()`, `min()/max()/clamp()`, CSS variables or `@media`/`@import`/`@font-face`.
- `display` may only be `block`, `inline`, `inline-block` or `none`. No flexbox, grid, tables or CSS columns.
- Layout tools you may use: normal flow, `float`/`clear`, `position: static | relative | absolute`, margins (incl. `auto`), padding, borders, `width`/`height`/`min-width`/`max-width` in px or %, `text-align`, `line-height`, `font-size` in px, colors.
- No `transform`, `transition`, `animation`, `position: fixed/sticky`.
- Do not use `<img>`, `<svg>`, `<table>`, `<input>`, `<button>`, `<textarea>`, `<select>`, `<iframe>`. Draw images as `<div>`s with a solid `background-color: #0000ff` and an explicit width and height; draw form fields and buttons as styled `<div>`s.

Structure requirements:
- Give every layout element a unique, meaningful `id` (lower-case, letters/digits/hyphens, e.g. `header`, `logo`, `nav`, `nav-item-2`, `sidebar`, `main`, `card-3`, `footer`). "Layout element" = any container, column, bar, card, image placeholder, button, or navigation item, i.e. every block or inline-block box that participates in the page layout. Plain text tags inside them (p, h1–h6, span, a inside a paragraph) do not need ids.
- Keep the visible text short but representative (you may shorten long paragraphs to 1–3 sentences), and reproduce at most the first ~1600 px of the page height.

Reproduce the layout of the screenshot as faithfully as you can at 1280 px. Return only the HTML in one ```html fenced block.
