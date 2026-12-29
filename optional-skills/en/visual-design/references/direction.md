# Choosing a Direction

Establish what the screen is for, collect principles from references, compare two or three directions, and let the user choose.

## 1. Establish the Purpose

Look for the following in the request, project documents, and existing screens. Ask only about items that would change the result a lot; write the rest down as assumptions and continue.

- Who opens this screen, in what situation, and what they want to finish
- The one thing that must be seen first and the one action that matters most
- Devices, screen sizes, and input (touch, mouse, keyboard, gamepad)
- What must stay: brand colors and fonts, component library, supported languages, dark mode
- The real amount of content: the longest title, an empty list, 1,000 items

When a request uses words such as "more polished", break it into the attributes below and confirm what should change. Do not tie one word to one style: "premium" does not mean black, gold, and serifs.

| Wording in the request | Attributes to check first |
|---|---|
| Polished, clean | Alignment, information hierarchy, whitespace, number of colors, unneeded borders |
| Premium | Proportion, quality of imagery and photos, fonts, material |
| Professional | Consistency, information density, exact terms and figures |
| Friendly, lively | Fonts, color contrast, shapes, copy, imagery, motion |
| Less AI-looking | The defaults in section 5 below, and a layout that shows what only this product has |
| Snappier | Press feedback, animation duration, loading indication |

## 2. Priorities by Kind of Screen

| Screen | Look after first | Common failure |
|---|---|---|
| Work tool, dashboard | Scanning, density, distinct states, keyboard use | So many cards and so much space that little fits on a screen |
| Landing or product page | One message on the first screen, imagery that shows the real product | Copy and decoration that would fit any product |
| Reading (articles, docs) | Line length, line height, heading levels | Small body text on very long lines |
| Forms, checkout | Steps, where the error is, a way back | Errors signaled by color alone |
| Shopping | Comparing products, price and terms, steps to buy | The total appears late and comparison is hard |
| Portfolio, showcase | The work comes first, a way to the next piece | Experimental controls that keep people from browsing |
| Public service | Finishing the task, accessibility, plain language | Agency promotion placed ahead of the application screen |
| Mobile app | Thumb reach, platform conventions, safe areas | A desktop layout squeezed down |
| Game HUD | Contrast that survives a changing background, little eye travel | Small text that cannot be read in combat |
| Game menu | Current focus, gamepad order, viewing distance | Small targets designed for a mouse |

## 3. Choose References

Start with the project's existing screens and material from the user. If you need more and can browse the web, pick three to five of mixed kinds.

| To learn about | Look at | Examples |
|---|---|---|
| Overall mood | Website galleries | [Land-book](https://land-book.com/), [Awwwards](https://www.awwwards.com/) |
| Flows and state screens | Collections of shipped products | [Mobbin](https://mobbin.com/), [uibowl](https://uibowl.io/) (Korean services) |
| Small movements | Micro-interaction collections and implementations | [Design Spells](https://designspells.com/), [Codrops](https://tympanus.net/codrops/) |
| Rules in writing | `DESIGN.md` collections | [Refero Styles](https://styles.refero.design/), [awesome-design-md](https://github.com/VoltAgent/awesome-design-md) |
| Font pairing and use | Typography collections | [Typewolf](https://www.typewolf.com/), [Fonts In Use](https://fontsinuse.com/) |
| Korean typesetting | Layout requirements and guidelines | [W3C Korean layout requirements](https://www.w3.org/TR/klreq/), [KRDS typography](https://www.krds.go.kr/html/site/style/style_03.html) (in Korean) |
| Color scales and palettes | Color tools | [Radix Colors](https://www.radix-ui.com/colors), [Leonardo](https://leonardocolor.io/) |
| Choosing and drawing charts | Data visualization guides | [Datawrapper blog](https://www.datawrapper.de/blog), [From Data to Viz](https://www.data-to-viz.com/) |
| Component behavior and states | Design systems written by their owners | [Material 3](https://m3.material.io/), [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/), [KRDS](https://www.krds.go.kr/) (Korean government) |
| Evidence for usability and accessibility | Standards, research | [WCAG 2.2](https://www.w3.org/TR/WCAG22/), [NN/G](https://www.nngroup.com/) |

Galleries and concept shots help find a direction; they are not evidence of usability or accessibility. Look for that evidence in standards, official guidelines, and research.

- Looking only at famous products in the same field makes results look alike. Include at least one case from another field that has the same problem.
- Award winners and concept shots often ignore real data, slow networks, and errors. Check flows in shipped products.
- For each reference, record **the principle to use**, **what to leave out**, and **a source link**. Write "titles are much larger than body text, so the list can be scanned by title alone", not "it looks clean".
- Do not use a reference you have not opened as evidence.

## 4. Write the Directions

Offer two or three. Options that differ only in color count as one; a separate direction differs in at least two of structure, type, color, and motion. When refining an existing screen, make one option keep the current direction.

If every option turns into a similar SaaS screen, start from different modes of expression below. Do not stop at picking a name; mixing them or using another is fine. A bento grid is a layout pattern and dark mode is a theme, so neither counts as a mode of expression.

| Mode | Traits | Watch out for |
|---|---|---|
| Minimal | Few colors, wide space, clear hierarchy | Controls and states get lost |
| Swiss | Strict grid, asymmetry, type first | The grid breaks when content length varies widely |
| Editorial | Publication typesetting, photos with text | Low density for a tool used often |
| Neo-brutalism | Thick borders, flat surfaces, strong color | Everything is emphasized, so hierarchy disappears |
| Utilitarian | High density, restrained color, function first | Overwhelms first-time users |
| Technical | Monospace type, lines and ticks, dark ground | Long text is hard to read |
| Playful | Round forms, illustration, bright color | Serious tasks lose trust |
| Organic, luxury | Warm or limited color, photography, material | Large images to load, faint contrast |

For each one, write:

- A one-line description and why it suits the purpose of this screen
- Layout: grid, density, and what the first screen contains
- Type: font and fallback, size steps, weights. Check that the glyphs of the supported languages exist
- Color: background, text, accent, and state colors with their roles, plus dark mode if it is needed
- Shape and depth: whether corners, borders, or shadows separate areas
- Motion: what moves, what does not, and how long it takes
- Start type, color, and motion values from [the details](craft.md)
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
- Taking a component library's default look as this product's direction

Hold choices made only to stand out to the same standard. Drop them if they make reading or operating harder.

## 6. After Agreement

Write the chosen direction in the [DESIGN.md format](design-md.md). Do not leave the rejected options in `DESIGN.md`. If several screens have to change in sequence, propose only the order, and start implementing when the user asks.
