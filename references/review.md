# Review and regression protocol

## Evidence
Capture baseline and changed output when possible. On web, representative widths: 320/390/768/1440 CSS px, adjusted to supported breakpoints. On mobile use representative small/large target devices, normal and increased font size, keyboard open where relevant. Verify light/dark only when supported. Exercise loading, empty, error, populated, long text and interaction states applicable to changed screen. Inspect screenshots and actual behavior; a screenshot alone cannot prove keyboard accessibility or working handlers.

## Findings format
`[U03][major] Settings > header — subtitle repeats heading. Remove visible subtitle; retain semantic heading. Verify screenshot and accessible heading tree.`
Severity: critical = inaccessible essential action, lost functionality, misleading critical data; major = observable gate violation causing hierarchy, comprehension or consistency problems; minor = local polish or weak visual rhythm. Scanner findings are candidates until examined. Mark each as confirmed, justified exception, false positive, fixed or unverified.

## Score (heuristic, not a measured quality guarantee)
Rate each of five dimensions 0–4: structure/surfaces, copy/icons, spacing/alignment, typography/hierarchy, interaction/accessibility. 0 unusable, 1 repeated substantial issues, 2 several issues, 3 mostly consistent with small issues, 4 no observed issue in checked scope. Total /20, convert to /100 by multiplying by five. Do not assign a score to an unobserved dimension; report partial coverage instead. Passing requires no unresolved confirmed critical/major gate failures in scope, regardless of numerical score. No rendering means visual acceptance remains unverified.

## Regression checks
- Compare navigation, primary actions, form fields, event handlers, validation, permissions, data and state to baseline.
- Verify no new arbitrary token values unless justified.
- Check visual edges, related vs unrelated gaps, legible text, focus and hit areas.
- Run available project tests and report exact outcome.
- Do not claim full-app compliance from a single changed screen.
