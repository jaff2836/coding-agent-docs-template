# Details of Type, Color, and Motion

Starting values for writing directions and points to check in a review. They are not standards. The user's chosen direction, an existing `DESIGN.md` and design system, and platform guidelines come first. A difference from these values is not a problem by itself; something has to happen to the user.

## 1. Typography

- Choose sizes and weights from a few defined steps. Do not invent new values screen by screen.
- Start Latin body text at 45–90 characters per line, spaces included ([Practical Typography](https://practicaltypography.com/line-length.html)). Do not use that count for CJK scripts such as Hangul. WCAG criterion [1.4.8](https://www.w3.org/WAI/WCAG22/Understanding/visual-presentation.html) (AAA) asks for a way to view text no wider than 80 characters (40 for CJK), so start Hangul at 40 or fewer and set the width from the rendered text.
- Use tabular numerals for numbers compared by position, such as tables, prices, and times. In CSS this is `font-variant-numeric: tabular-nums`, and the font has to support it.
- Keep differences in width and height between the fallback and the web font from shifting the layout after it loads.

## 2. Korean Text

Check these when the content includes Korean.

- Do not carry over negative letter spacing or heading line height tuned for Latin text. Set them from rendered Korean sentences.
- Hangul has no capital letters. Replace emphasis and distinctions made with uppercase by weight, size, or color.
- To stop lines breaking inside a word, use `word-break: keep-all`, and use `overflow-wrap: anywhere` so strings with no break point, such as long URLs, do not overflow. `keep-all` also stops line breaking in Japanese and Chinese, so do not apply it to those languages.
- In sentences that mix Hangul, Latin letters, and numbers, check that size, weight, and baseline do not look uneven. The fallback font also needs Hangul glyphs, and set the document's `lang`.

## 3. Color

- Separate three layers: primitive colors (for example, blue 600) → roles (for example, primary action, body text, danger) → components. Screens and components use role names, and add the component layer only when roles alone cannot tell states apart.
- Build a theme by giving the same roles different values.
- Define roles not only for background, text, and borders but also for hover, pressed, disabled, success, warning, and danger.
- For text on a translucent surface or an image, judge contrast from the composited color where the background is least favorable.

## 4. Motion

| Movement | Starting duration |
|---|---|
| Immediate response such as press, toggle, or check | About 100ms |
| Tooltip, dropdown, small expansion | 150–250ms |
| Large screen change such as a dialog or panel | 200–300ms |
| Screen transition, long travel | Up to 400ms |

- Keep movement that people see repeatedly while working short and subtle. Go beyond these values for completion celebrations or brand moments only when they are rare.
- Start with `ease-out` for entering, `ease-in` for leaving, and `ease-in-out` for moving while staying on screen. Make leaving shorter than entering.
- Prefer `transform` and `opacity`. If you animate properties that force layout, such as width, height, or position, check for stutter.
- Under the reduced motion setting, remove movement, scaling, and parallax but keep a sign that the state changed.

Durations and easing were compiled on 2026-12-29 with reference to the [NN/G article on animation duration](https://www.nngroup.com/articles/animation-duration/) and [Carbon Motion](https://carbondesignsystem.com/elements/motion/overview/).
