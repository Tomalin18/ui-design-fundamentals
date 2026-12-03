# Product patterns (choose by task, not aesthetic preset)

| Screen | Preferred structure | Avoid |
|---|---|---|
| Settings | Section headings, rows, switches, separators | A card and subtitle for every setting |
| Dashboard | Main decision first, compact metrics, table/chart where needed | Identical KPI cards for every fact, fake sparklines |
| Commerce catalog | Product image grid or list, meaningful price and availability | Extra card around each text field, decorative labels |
| Product detail | Image, title, price, variants, purchase action, grouped information | Every paragraph boxed, duplicate purchase actions |
| Form | Labels, fields, related groups, validation near input | Nested cards, placeholder-only labels, redundant help |
| Chat | Message stream, composer, meaningful attachment previews | Card around entire message history, decorative bot greeting |
| Content / editorial | Reading hierarchy, appropriate measure, media | Card grid for continuous narrative |
| Landing page | Clear proposition, evidence, relevant call to action | Repeated icon-title-description grids with generic claims |
| Onboarding | One clear task per step, progress when useful | Repeated welcome text and unnecessary confirmation steps |
| Learning / game | Progress, question, answer choices, feedback, primary action | Generic SaaS cards surrounding all game elements |
| Empty state | State + useful next action; explain only where needed | Three versions of the same message |
| Error state | What happened, what can be done, preserve input | Decorative apology without recovery |

## Concrete redesign example
Settings before: page title and generic subtitle; white card for each switch, each with an emoji, title and restated description; irregular 11/19/27 spacing.
Settings after: page title; group related settings by meaning; consistent rows with labels and switches; helper text only for non-obvious effects; use consistent section and row tokens; retain accessible labels and all toggle handlers.

## Counterexamples that must survive cleanup
Product cards showing separate purchasable items; independently selectable answers; required destructive-action warning; status badges indicating actual fulfillment; user-entered emoji; branded mascot; help text describing a real restriction; system-native grouped lists.
