# Foundations and tokens

Existing accessible project tokens win. Fallbacks below are starting points, not universal mandates. Use CSS rem/logical properties for scalable web typography where appropriate, React Native logical units, iOS points, Android dp/sp, Flutter logical pixels.

| Role | Fallback |
|---|---|
| Space scale | 4, 8, 12, 16, 24, 32, 48, 64 |
| Icon/text gap | 8 |
| Label/control gap | 8 |
| Related rows | 8–12 |
| Screen inset | mobile 16–24; desktop 24–32 or existing shell |
| Separate sections | 24–32 mobile; 32–48 roomy desktop |
| Card padding (if justified) | 16–24 |
| Body text | web 14–16; mobile 15–17 logical units |
| Secondary text | 12–14, readable and sufficient contrast |
| Section heading | 18–22 |
| Screen heading | 24–32 (native large title may differ) |
| Body line height | roughly 1.4–1.6, adapted to script/font |
| Radius roles | small 6–8; surface 12–16; pill only when meaningful |

## Spatial grammar
Use smaller gaps within a group than between groups. Heading belongs visually to its content: typically greater separation above than below. Equal semantic roles share tokens even when implemented in different components. Avoid stacked margins and double-padding. Use layout gap or a clear ownership convention. Optical alignment, hairlines, safe-area insets and platform system sizes can legitimately depart from the scale; document purposeful exceptions. Inspect computed/rendered spacing, not only class names. Dense data screens may use smaller tokens without becoming inconsistent.

## Type and language
Define roles such as title, section, body, secondary, caption and numeric; use weight and size intentionally. Do not shrink critical text to squeeze into a fixed height. Avoid gratuitous uppercase, letter spacing and font mixing. CJK requires suitable fallback fonts and locale-appropriate line breaking; test Traditional Chinese, Japanese and English where supported. Allow wrapping and expansion at larger system font settings. Use tabular numbers where comparison matters. Use truncation only when full information is available by an accessible path.

## Color and components
Use semantic roles (background, surface, text, muted, border, accent, danger, success, focus). Status is not color alone. Use accent on priority actions and meaningful state, not every section. Prefer one shared button, field, list row and dialog system with semantic variants. Preserve native control conventions. Ensure dark mode tokens if the product supports dark mode. Do not globally replace existing visual identity to satisfy a generic fallback.

## Minimal token example (illustrative)
```css
:root {
  --space-1: .25rem; --space-2: .5rem; --space-3: .75rem;
  --space-4: 1rem; --space-6: 1.5rem; --space-8: 2rem;
  --gap-related: var(--space-2); --gap-section: var(--space-8);
  --inset-page: var(--space-6);
}
```
```ts
const spacing = { xs: 4, sm: 8, md: 12, lg: 16, xl: 24, section: 32 } as const;
```
These examples do not require adopting CSS or TypeScript in another stack.
