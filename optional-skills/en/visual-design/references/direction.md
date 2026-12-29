# Choosing a Direction

Establish what the screen is for, collect principles from references, compare two or three directions, and let the user choose.

## 1. Establish the Purpose

Look for the following in the request, project documents, and existing screens. Ask only about items that would change the result a lot; write the rest down as assumptions and continue.

- Who opens this screen, in what situation, and what they want to finish
- The one thing that must be seen first and the one action that matters most
- Devices, screen sizes, and input (touch, mouse, keyboard, gamepad)
- What must stay: brand colors and fonts, component library, supported languages, dark mode
- The real amount of content: the longest title, an empty list, 1,000 items

## 2. Priorities by Kind of Screen

| Screen | Look after first | Common failure |
|---|---|---|
| Work tool, dashboard | Scanning, density, distinct states, keyboard use | So many cards and so much space that little fits on a screen |
| Landing or product page | One message on the first screen, imagery that shows the real product | Copy and decoration that would fit any product |
| Reading (articles, docs) | Line length, line height, heading levels | Small body text on very long lines |
| Forms, checkout | Steps, where the error is, a way back | Errors signaled by color alone |
| Mobile app | Thumb reach, platform conventions, safe areas | A desktop layout squeezed down |
| Game HUD | Contrast that survives a changing background, little eye travel | Small text that cannot be read in combat |
| Game menu | Current focus, gamepad order, viewing distance | Small targets designed for a mouse |

## 3. Choose References

Start with the project's existing screens and material from the user. If you need more and can browse the web, pick three to five of mixed kinds.

| To learn about | Look at | Examples |
|---|---|---|
| Overall mood | Website galleries | [Land-book](https://land-book.com/), [Awwwards](https://www.awwwards.com/) |
| Flows and state screens | Collections of shipped products | [Mobbin](https://mobbin.com/), [uibowl](https://uibowl.io/) (Korean services) |
| Small movements | Micro-interaction collections | [Design Spells](https://designspells.com/) |
| Rules in writing | `DESIGN.md` collections | [Refero Styles](https://styles.refero.design/) |

- Looking only at famous products in the same field makes results look alike. Include at least one case from another field that has the same problem.
- Award winners and concept shots often ignore real data, slow networks, and errors. Check flows in shipped products.
- For each reference, record **the principle to use**, **what to leave out**, and **a source link**. Write "titles are much larger than body text, so the list can be scanned by title alone", not "it looks clean".
- Do not use a reference you have not opened as evidence.

## 4. Write the Directions

Offer two or three. Options that differ only in color count as one; a separate direction differs in at least two of structure, type, color, and motion. When refining an existing screen, make one option keep the current direction.

For each one, write:

- A one-line description and why it suits the purpose of this screen
- Layout: grid, density, and what the first screen contains
- Type: font and fallback, size steps, weights. Check that the glyphs of the supported languages exist
- Color: background, text, accent, and state colors with their roles, plus dark mode if it is needed
- Shape and depth: whether corners, borders, or shadows separate areas
- Motion: what moves, what does not, and how long it takes
- Principles used and their sources
- Cost and risk: new fonts or libraries, number of screens to change, performance

Below the comparison table, give your recommendation and the reason, then let the user choose. If tools allow, you may show one representative screen as a simple mockup. Keep mockup files outside the repository.

## 5. Do Not Lean on Defaults

Picked without a reason, these make a product indistinguishable from others. Use them only when the purpose of this screen explains them.

- Purple-to-blue gradients, frosted glass, glows
- Three equal cards, each with an icon, a title, and two lines of text
- Rounded cards around every area, with more cards inside
- The same entrance animation on every element
- Emoji, badges, invented numbers, and invented testimonials unrelated to the content

Hold choices made only to stand out to the same standard. Drop them if they make reading or operating harder.

## 6. After Agreement

Write the chosen direction in the [DESIGN.md format](design-md.md). Do not leave the rejected options in `DESIGN.md`. If several screens have to change in sequence, propose only the order, and start implementing when the user asks.
