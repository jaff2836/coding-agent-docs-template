# Review Checklist

Review existing screens and leave a single `visual-design-report.md`. Do not edit UI code or other documents while reviewing.

## 1. Baseline and Scope

- Record the branch, the commit, and whether there are uncommitted changes. Outside a Git repository, record the path and the time of the review.
- Decide which screens to review. With none specified, pick three to five screens from the most used flow and list the ones left out.
- If there is a root `DESIGN.md` or design system document, check what it is for first. Use only its visual rules, such as color, type, spacing, and components, as the baseline. Leave out a document with another purpose, such as a system design, and say so in the report. When a visual rule and the code differ, do not assume which one is right; report the difference as a problem.

## 2. How to Check

If you can render the screens, check narrow and wide sizes, light and dark themes, and the default, empty, loading, and error states. With no sizes specified, start with widths of 320, 390, 768, and 1440px. Record the sizes and states you checked in the report.

If you can only read code, read the color, size, and spacing values and the branches for each state. Contrast can be calculated from color values, but record real overlap, clipping, and the feel of motion as unverified.

If the project already has an automated accessibility check (axe and the like), use its results as evidence. Automated checks find only part of the problems, so do not report a criterion as met because they passed.

## 3. What to Check

Use [the details](craft.md) as well when looking at values for typography, Korean text, color, and motion.

**Hierarchy and layout**

- Is the most important content and action seen first? Do several emphasized items drown each other out?
- Are things that sit close together related, and does spacing follow defined steps?
- Does the layout hold with long titles, empty lists, and many items?
- Are boxes stacked, as in cards inside cards, where spacing would separate things?

**Typography**

- Can the steps of size and weight be told apart? Are several nearly equal sizes mixed?
- Do line length and line height suit reading? Do lines break in awkward places in the supported languages?
- Does the font cover the supported languages, and does the layout stay still while it loads?

**Color and themes**

- Does each color have one role? Is the accent color also used as decoration, so its meaning blurs?
- Are there colors written directly in code instead of tokens?
- Does the dark theme keep contrast and depth instead of only inverting colors?

**Shapes and icons**

- Do corners, borders, and shadows follow defined rules, and do differences in depth match what actually sits on what?
- Are icon families, stroke weights, or sizes mixed? Is there an icon without text whose meaning cannot be told?

**States and feedback**

- Are there hover, focus, pressed, disabled, loading, error, and success states?
- On first entry, empty, partly loaded, offline, and no-permission screens, can people tell what to do next?
- Does the state stay correct after repeated presses or quick switching?
- Is there information or a control that appears only on hover?
- Do errors say where they are and how to fix them? Are actions that are hard to undo set apart?
- Is any choice tricked or obstructed, such as with preselected consent, a hard-to-find cancellation, or unfounded deadline pressure?

**Charts** (when it applies)

- Does the chart type fit the question it answers (comparison, trend, composition, distribution)?
- Can people tell what they are looking at from the title, units, and labels alone? When bar length compares amounts, does the baseline start at zero? When the two ends are the values, as in a Gantt chart or a range bar, are they placed correctly?
- Are series distinguished by more than color?

**Motion**

- Does movement explain a change or a relationship? Is there looping movement that only decorates?
- Does animation make people wait during frequent actions?
- Does it follow the reduced motion setting?

**Accessibility**

Review the web against WCAG 2.2 AA. For apps and games, follow the platform guidelines first and use the values below as a guide.

- Text contrast of at least 4.5:1, and at least 3:1 for large text (24px or more, or about 18.7px or more when bold), except for inactive controls, pure decoration, logos and brand names, text nobody can see, and text in a picture that has other significant content (1.4.3)
- Contrast of at least 3:1 for the visuals needed to identify a control and its state or to understand the content, except for inactive controls, controls left at the browser's default appearance, and graphics whose presentation is essential (1.4.11)
- No information conveyed by color alone
- Usable with a keyboard alone, with a visible focus and an order that matches the layout
- Recommended (ARIA APG patterns): opening a modal dialog or an ARIA `menu` moves focus into it, and closing it returns focus to the opener or to where the task continues. While a modal is open, `Tab` and `Shift+Tab` do not reach the content behind it. A list of navigation links that a button expands may leave focus on the button and be entered with `Tab`. Do not report a departure from a pattern alone as a WCAG failure; judge by whether it works with a keyboard (2.1.1), whether the keyboard alone can close or leave it, with the method explained when it takes more than unmodified `Tab` or arrow keys or another standard exit (2.1.2), whether the focus order preserves meaning and operation (2.4.3), and whether author-created content entirely hides the focused element (2.4.11). Content the user opened does not fail 2.4.11 if the focused element can be revealed without moving focus, and content the user can move is judged at its initial position
- Inputs have a label or instructions (3.3.2) and an accessible name (4.1.2). The accessible name contains the visible label text (2.5.3). A persistently visible label is a recommendation beyond the criteria; do not rely only on a placeholder that disappears on typing
- Targets of at least 24×24 CSS px, except when they have enough spacing, when the same function is available through another control on the same page that meets the size, when they are links inside a sentence, when the browser sets their size, or when that presentation is essential (2.5.8). Around 44px is recommended on touch screens
- Content and functions remain when text is enlarged to 200%, except captions and images of text (1.4.4)
- Content that scrolls vertically keeps its content and functions at a width of 320 CSS px without horizontal scrolling, except for parts that need a two-dimensional layout for use or meaning, such as maps, diagrams, data tables, and game screens (1.4.10)
- Nothing flashes more than three times a second, or the flash stays below the general and red flash thresholds (2.3.1). If you could not measure the thresholds, report it as unverified, not as a failure
- Moving content that starts by itself, lasts more than five seconds, and appears alongside other content can be paused, stopped, or hidden. Content that starts updating by itself and appears alongside other content can be paused, stopped, or hidden, or its update frequency changed, even when it takes less than five seconds. Both have an exception when it is essential to the activity (2.2.2)

**Game UI** (when it applies)

- Can the HUD be read over bright backgrounds, dark backgrounds, and scenes full of effects?
- Can text be read at the distance and size of a TV or a handheld? Does it stay within the safe area at the screen edges?
- Can a gamepad reach every menu, and is the current position clear?
- Can screen shake, flashing, subtitle size, and color distinctions be changed in the settings?

## 4. Priority

- **High:** A main task cannot be finished, or content cannot be read
- **Medium:** The task can be finished, but people get lost or make mistakes easily, or an accessibility criterion is not met
- **Low:** Consistency or finish suffers, with little effect on use

Do not report differences in taste. If you cannot write what happens to the user, leave it out. If you cannot tell whether a design is intentional, move it to the questions.

## 5. Report

**Location:** `docs/visual-design-report.md` if the repository has `docs/`, otherwise `visual-design-report.md` at the root. If a file with that name exists, do not overwrite it; append `-<YYYYMMDD-HHMM>` to the name. If that name exists too, append `-2`, `-3`, and so on until the name is free.

Write it in English. Keep code identifiers, paths, and configuration keys verbatim.

```markdown
# Visual Design Report

## 1. Summary
- Main conclusion, number of problems per priority, the one to three to fix first

## 2. Baseline and How It Was Checked
- Branch, commit, whether there are uncommitted changes
- Screens reviewed and screens left out
- How it was checked (rendered or code only), with the sizes, themes, and states covered
- Criteria applied (`DESIGN.md`, WCAG, and so on)
- Result by area: for each group of checks, one of `problem`, `no problem`, `unverified`, or `not applicable`. Use `no problem` only when you checked every applicable item in the group. When you checked only some, write `problem` if you found one and `unverified` otherwise, and name the items you did not check

## 3. What Works
- What to keep while fixing, and why

## 4. Problems
In priority order, for each problem:
- ID, title, priority
- Location: screen and `file:line`
- Evidence: what was observed or measured, marked as verified or inferred
- What happens to the user
- Fix: the smallest change that works within the existing design

## 5. Not Verified
- Items and what would be needed to verify them

## 6. Questions That Need a Decision
```
