# How [product] looks

Version ___, [date]. Owner: [name]. Next review: [date]. Tag every line **Decided** or **Proposed**.

**Two rules for this page.**
1. **Everything is a number or a code, never an adjective.** "Warm and friendly" cannot be built. `#1A4D3A`, 16px and a radius of 999 can.
2. **Only the name is hard to change later.** Everything on this page is a first version. Change it when you learn something, and change it in `tokens.css` first.

---

## 1. Colours

Four to six. Each has one job. Say how much of the screen each one may take.

| Name | Code | Its job | Share of the screen | Readability check |
|---|---|---|---|---|
| Background | `#______` | | | |
| Text | `#______` | | | ___:1 on background |
| Accent | `#______` | | at most ___% | ___:1 on background |
| | `#______` | | | |
| | `#______` | | | |
| | `#______` | | | |

Readability check: the contrast ratio of each colour against the background it sits on. Body text needs at least 4.5:1 (WCAG AA). Check also that the accent is never the only way to tell two things apart.

## 2. Type

One or two typefaces.

| Typeface | Weights | What it is for | Licence checked |
|---|---|---|---|
| | | | yes / no |
| | | | yes / no |

| Level | Size | Line height | Weight | Used for |
|---|---|---|---|---|
| Display | __px | | | |
| Heading | __px | | | |
| Body | __px | | | |
| Small | __px | | | |
| Label | __px | | | |

Fallback if the typeface fails to load: ______

## 3. One distinctive thing

One only. A mark, a mascot, a signature image, a layout device, a colour pair or a type treatment: the thing that would still say "[product]" with the name covered.

- **What it is:** ______
- **Why it exists, in one paragraph:** ______ (this is the line that stops the next person deleting it)
- **The rules for using it:** where it appears ______, minimum size ______, clear space ______, colours it may use ______, what is never done to it ______
- **The six checks:**
  - [ ] Can it be owned, or does someone already hold it as a trademark? (a lead, not legal clearance)
  - [ ] Does no rival already own it in people's heads?
  - [ ] Does it still work at 16px and in one colour?
  - [ ] Can it be written as exact values, so it comes out the same every time an AI builds it?
  - [ ] Will you still want to use it in year four?
  - [ ] Does it survive if what the product does changes?
- **Where the file lives:** ______

## 4. A few layout numbers

- Spacing scale: ___ / ___ / ___ / ___ / ___ px
- Corner shape: radius ___px on cards, ___px on buttons, ___px on inputs
- Page margins: ___px on mobile, ___px on desktop
- Maximum text width: ___ characters
- Smallest tap target: ___px

## 5. Refusals

What it will never look like. As specific as the rules above.

- Never ______
- Never ______
- Never ______
- It must never look like [a rival or a category habit], because ______

## 6. Inspirations

Five to eight, most from outside the category. Each is an idea to learn from. Nothing is copied: no artwork, wording, layout, name or code from another product.

| Product | Its field | The exact part | The idea behind it | Our own version |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |
| | | | | |
| | | | | |

Where this list lives, and who checks new work beside it: ______

## 7. The tokens file

The same values, in `foundation/brand/tokens.css`, so an AI reads them when it builds a screen. This file is the only place the values live. Screens use the variables and never type a colour code directly.

```css
:root {
  /* colours */
  --color-bg: #______;
  --color-text: #______;
  --color-accent: #______;
  --color-muted: #______;
  --color-surface: #______;

  /* type */
  --font-display: "______", ______;
  --font-body: "______", ______;
  --size-display: __px;
  --size-heading: __px;
  --size-body: __px;
  --size-small: __px;

  /* layout */
  --space-1: __px;
  --space-2: __px;
  --space-3: __px;
  --space-4: __px;
  --radius-card: __px;
  --radius-button: __px;
  --margin-page: __px;
}
```

## 8. One real screen as proof

Two or three directions were built as the real product screen with real content, never as mood boards. One was picked.

| Direction | What made it different | The ideas it learned from | Picked? |
|---|---|---|---|
| A | | | |
| B | | | |
| C | | | |

- **The screen picked:** [file or link]
- **What was taken from the others:** ______
- **Cover the name:** next to the rivals' screens, can someone still tell which one is ours? ______
- **Readability, focus and tap targets checked:** yes / no
