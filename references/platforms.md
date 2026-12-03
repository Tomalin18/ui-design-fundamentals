# Platform-specific requirements

## Web / PWA
Use semantic HTML, keyboard-operable controls, visible focus, appropriate headings and landmarks. Use real buttons/links according to action. Check reflow at 320 CSS px where WCAG applies, desktop widths and zoom; allow necessary two-dimensional content such as data tables with accessible overflow. WCAG 2.2 AA target size is 24×24 CSS px subject to its exceptions; prefer 44×44 for touch-friendly controls where practical. Contrast targets: normal text 4.5:1, large text 3:1, relevant UI boundaries/graphics 3:1 as defined by WCAG. Do not rely on hover for essential actions. Use reduced-motion preferences and test keyboard navigation. Mobile web must handle safe-area, dynamic viewport and virtual keyboard where relevant.

## Native mobile: iOS / Android / React Native / Expo / Flutter
Use existing navigation architecture and system back behavior. Prefer native conventions and meaningful bottom tabs, not a fixed tab count. Respect safe-area and system bars without double insets. Aim for iOS 44pt and Android 48dp touch targets; visual icons may be smaller if hit regions do not overlap. Support Dynamic Type/font scaling, screen reader semantics, logical reading order, keyboard and scroll behavior. Test small devices, long labels, landscape if supported, and real interaction states. Sheets and modals must match the task, allow dismissal when safe and maintain focus/accessibility. Use haptics sparingly for meaningful feedback. Respect reduced motion; do not block completion with decorative animation.

React Native: reuse theme and shared components; verify actual Pressable hit area, accessibilityRole/Label where needed, keyboard avoidance and font scaling. Do not import web-only CSS, DOM or browser assumptions into native code. Expo: inspect installed versions before selecting APIs. SwiftUI/UIKit: prefer existing system components and Dynamic Type. Compose: use appropriate Material roles and sp. Flutter: use ThemeData and semantic controls. Never migrate frameworks for style alone.

## Desktop applications
Preserve keyboard shortcuts, menu conventions, resizable panes and dense workflows. Avoid mobile-sized cards as a default. Support pointer and keyboard, predictable focus and resizing. Do not hide important commands purely to reduce chrome.

## Game-like / expressive interfaces
Brand-approved illustrations, character reactions, expressive controls, layered surfaces and deliberate motion are legitimate. Preserve instructional clarity, accessibility and stable interaction areas. Distinguish functional game tiles from decorative cards. Emoji as a lesson subject or player content is not UI chrome.

## Standards references
- https://www.w3.org/TR/WCAG22/
- https://developer.apple.com/design/human-interface-guidelines/
- https://m3.material.io/
