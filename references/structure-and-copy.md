# Structure, surfaces and UI copy

## Container decision
1. Is the content a normal heading, paragraph, form section or list? Use plain layout first.
2. Is it one item in a collection with an independent identity, preview, or action (product, course, media)? A card may be useful; compare with a row.
3. Is it a selectable option or independent widget whose boundary communicates interaction or ownership? Use a bounded surface only if the boundary helps.
4. Is the need simply to separate sections? Use spacing, a heading, or a divider before adding border, fill and shadow.
5. Is there already a bounded parent? Prefer internal layout. A nested surface may be legitimate for a real separate interactive object, embedded preview, or system-defined component, not for decoration.
6. If removing the border, background and radius does not reduce understanding, remove them.

Do not count implementation wrappers as visual cards. A layout View/div is not necessarily a card. Repeated product cards and game level tiles may be entirely appropriate. Avoid turning a settings screen, detail page or single form into a grid of unrelated panels.

## Copy decision
For each visible string, ask what fact or action would be lost if removed. Keep unique eligibility, consequences, constraints, guidance, units, time range, context, errors and required disclosures. A heading needs no subtitle by default. Prefer contextual helper next to the relevant input rather than a generic page introduction. Never remove accessible names or semantic headings because visible copy is reduced.

| Before | After |
|---|---|
| 設定 / 自訂您的個人使用體驗 | 設定 |
| 商品管理 / 輕鬆管理所有商品 | 商品管理 |
| 最近活動 / 查看近期的所有活動 | 最近活動 |
| 歡迎回來！準備開始今天的旅程？ | Directly show the next meaningful action, unless greeting is a product feature. |
| 尚無商品 / 您可以新增您的第一個商品 / 新增商品 | 尚無商品 + 新增商品 button |
| 刪除帳號 / 此操作無法復原 | Keep both; the consequence is meaningful. |
| 發布 / 將同步公開至日本站 | Keep if the destination is otherwise unclear. |

Avoid decorative overlines, generic marketing claims inside working tools, repeated section numbering and badges such as NEW without an actual state. Use action verbs and concrete nouns. Do not invent product claims, testimonials or data.

## Iconography
Use the existing icon library or platform symbols; retain consistent optical weight, alignment and size. Add an icon only if it communicates an action, category, status, or navigation cue. Label ambiguous icons and provide accessible names for icon-only buttons. Do not substitute Unicode symbols or emoji for a missing icon; ordinary punctuation, mathematical symbols, currency and language characters are unaffected. Emoji are allowed in user messages, reactions, emoji pickers, lesson material, explicitly approved game assets and content whose meaning depends on them. Do not strip user content.

## Decoration
Use badges for real statuses, tags or counts; pills for semantic chips, segmented controls or deliberate style. Shadows convey elevation or an approved material. Gradients, glass, illustrations and expressive game chrome require a brand or interaction purpose. Do not replace emoji with a meaningless icon in every heading. Removing redundant chrome is often the correct fix.
