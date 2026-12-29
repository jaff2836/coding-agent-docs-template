# DESIGN.md Format

`DESIGN.md` records visual design rules for people and AI to read together. It follows the [open specification from Google](https://github.com/google-labs-code/design.md). The [Stitch guide to DESIGN.md](https://stitch.withgoogle.com/docs/design-md/overview) explains the idea with an example. The specification version is `alpha`, and the content below was checked on 2026-12-29. The specification may have changed, so if you can browse the web and an item could change the result, check the original again.

## 1. Structure

- Tokens (YAML) are the exact values; the prose explains when and why to use them. If they differ, the tokens win.
- Put tokens in the front matter at the top of the file or in `yaml` code blocks inside each section. Defining the same top-level key in two places is an error.
- Sections use `##` headings in the order below. Sections you do not need can be left out. Use the exact names so tools recognize them.

| Order | Section | What to write |
|---|---|---|
| 1 | `Overview` | The product's character, its users, the impression and mode of expression, and the accessibility target. The basis for decisions no rule covers |
| 2 | `Colors` | The role of each color and where not to use it |
| 3 | `Typography` | Fonts, fallbacks, and the use of each level |
| 4 | `Layout` | Grid, spacing steps, content width, and changes by screen size and input method |
| 5 | `Elevation & Depth` | Whether shadows, borders, or tonal layers show depth |
| 6 | `Shapes` | Rules for corners and shapes |
| 7 | `Motion & Micro-interaction` | What moves and what does not, durations, reduced motion |
| 8 | `Voice & Content Strategy` | Tone, terms, and copy for buttons, empty screens, and errors |
| 9 | `Components` | Look and states of buttons, inputs, cards, and so on, plus the icon family and rules for photos and illustration |
| 10 | `Do's and Don'ts` | What to always do and what to avoid |

## 2. Tokens

```yaml
---
version: alpha
name: Example Product
colors:
  primary: "#1F4B3F"
  on-primary: "#FFFFFF"
  light:
    surface: "#FBFAF7"
    on-surface: "#1C1C1A"
  dark:
    surface: "#141513"
    on-surface: "#ECEBE6"
typography:
  body-md:
    fontFamily: Source Sans 3
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.6
rounded:
  md: 8px
spacing:
  sm: 8px
  md: 16px
motion:
  state-change:
    duration: 120ms
    delay: 0ms
    timingFunction: ease-out
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.body-md}"
    rounded: "{rounded.md}"
    padding: 12px
---
```

- Colors are CSS color strings. If you define `colors`, include `primary`. Lengths use `px`, `em`, or `rem`, and times use `ms`.
- Refer to another token with braces, as in `{colors.primary}`.
- Write the look of each state as a separate entry with a related name, such as `button-primary-hover`.
- Component properties are `backgroundColor`, `textColor`, `typography`, `rounded`, `padding`, `size`, `height`, and `width`. The lint tool warns about any other property.
- List sections you left undecided on purpose under `omitted`, with the reason.
- When an app or a game engine uses other units, use the units of the specification in the tokens and explain the reference resolution and the conversion in the prose.

## 3. Record from Code

1. Find the theme configuration, CSS variables, design token files, shared components, and theme resources of the game engine.
2. Collect color, font, size, spacing, corner, and motion values with how often each is used. Count values written separately on each screen too.
3. Write values used in several places for the same role as tokens. Prefer token names that already exist.
4. Do not turn values used once or twice, or near duplicates, into rules. List them in your reply as values that do not fit.
5. Write only what you confirmed in code. Mark inferred content, such as the character or intent in `Overview`, as "inferred" in the prose and ask for confirmation.

When recording, do not fix values or decide new ones. If you find a problem such as low contrast, mention it in your reply and write the current value in `DESIGN.md`.

## 4. Check

- Check that every token reference points to an existing name, that the sections are in order, and that no key or heading appears twice.
- Calculate the contrast of text and background pairs. Normal text needs at least 4.5:1.
- The official check is `npx @google/design.md lint DESIGN.md`. It downloads a new package, so run it only when it is already installed or the user agrees. If you did not run it, say so. On Windows, use `npx -p @google/design.md designmd lint DESIGN.md`.
