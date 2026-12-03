---
name: ui-design-fundamentals
description: Enforce practical UI design quality across web, native mobile, React Native, Expo, Flutter, desktop and game-like product interfaces. Use whenever creating, modifying, reviewing or implementing user-facing UI, including small component changes. Prevent card overuse, redundant subtitles, inconsistent spacing, decorative emoji, arbitrary typography, excessive chrome and inaccessible interactions. Preserve existing product identity and behavior.
---
# UI Design Fundamentals

## Mission
Make the interface easier to understand and operate, not merely prettier. Apply these rules to every changed screen and component. Do not impose a visual style, framework, color palette, or blanket minimalist aesthetic.

## 1. Read the product before editing
- Inspect AGENTS.md, DESIGN.md, existing screens, theme tokens, shared components, icon system and target platforms. Prefer existing conventions over invented defaults.
- Identify the screen's main job, primary action, information hierarchy, content density, and relevant states. For existing work, capture a baseline if rendering is available.
- Scope changes to the request. Preserve routes, handlers, data, permissions, accessibility and business behavior. Do not introduce libraries or rewrite navigation merely to improve appearance.
- If no design system exists, derive a small semantic token set from existing UI or use the fallback in references/foundations.md. Document durable decisions only when appropriate to the task.

## 2. Non-negotiable quality gates
| ID | Rule | Acceptance condition |
|---|---|---|
| U01 | No default cards | Every visually bounded surface has an identifiable grouping, selection, interaction, or separation purpose. Ordinary sections remain on the canvas. |
| U02 | No gratuitous nesting | Avoid card inside card; use internal rows, spacing or dividers. Nested independent interactive surfaces require a concrete reason. |
| U03 | No redundant copy | A title, subtitle, helper or badge must contribute distinct information. Remove restatements, generic welcome lines and decorative eyebrows. |
| U04 | No decorative emoji | Never introduce emoji as UI chrome, icons, bullet points, statuses or filler. Preserve user content and explicitly intended expressive content. |
| U05 | Consistent spacing | Same semantic relationship uses the same spacing token; related elements are closer than unrelated groups. |
| U06 | Consistent typography | Reuse semantic text roles; no arbitrary sizes, weights, line heights or tracking. Respect locale and text scaling. |
| U07 | Consistent alignment | Shared edges, baselines, control heights and icon alignment follow intentional grid or component patterns. |
| U08 | Meaningful visual hierarchy | Primary action and essential content are clear; no arbitrary badges, multiple competing accents or unnecessary borders. |
| U09 | Accessible interaction | Visible focus where applicable, labeled controls, sufficient contrast, practical touch targets, accessible states and reduced motion. |
| U10 | Preserve function | No lost actions, broken routes, fake data, hidden errors or inaccessible controls during visual changes. |

A gate fails when a violation is observed and has no documented legitimate purpose. User-requested expressive styling may justify aesthetic exceptions, never silently waive accessibility or functional integrity. Do not remove safety, billing, consent, legal or error explanations just to reduce copy.

## 3. Design and implement
1. Start with content hierarchy and layout, not containers. Apply the container decision process in references/structure-and-copy.md.
2. Choose semantic tokens and existing components; define variants only when necessary. See references/foundations.md.
3. Apply platform-specific constraints in references/platforms.md and scenario guidance in references/patterns.md.
4. Implement real states: loading, empty, error, disabled, success, long content and permissions where relevant. Keep text concise and actionable.
5. For reviews, list observed issues with rule ID, location, impact, fix and verification. For implementation, fix issues in scope rather than merely listing them.

## 4. Verify actual output
- Run existing tests, type checks and relevant lint when available. Optional: `python3 <skill-dir>/scripts/ui_scan.py <project-dir>` for source-level hints; never treat hints as proven violations.
- Render changed screens if tooling permits. Inspect at representative viewport/device sizes, with realistic content, long labels, text scaling, keyboard/focus and relevant theme/state. Use actual screenshots, not claims based solely on source.
- Compare to baseline for existing screens and check functionality. Apply references/review.md. Fix gate failures, then recheck.
- If rendering or tests cannot run, state exactly what remains unverified. Never claim visual or functional verification that did not happen.
- Return concise change summary and verification evidence; mention meaningful exceptions and remaining risks. Do not print this entire checklist unless asked.

## Reference routing
- Cards, labels, icons, copy: references/structure-and-copy.md
- Spacing, type, color, components: references/foundations.md
- Web, native, desktop, accessibility: references/platforms.md
- Dashboard, commerce, content, chat, games: references/patterns.md
- Audit, rubric, screenshots, regression: references/review.md
