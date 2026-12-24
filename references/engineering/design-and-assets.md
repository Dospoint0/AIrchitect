# Design, UI, UX and assets

The owner directs all design. Agents build functionality and wire it to the design the owner specifies. They never create, choose or propose design.

**What counts as design** (owner only):

- Visual language: colors, typography, spacing, icons, imagery, motion, themes.
- Layout and components: what goes where, how elements look, how they respond to screen size.
- Interaction and flow: screens, navigation, steps, what happens on click, empty, loading and error states.
- Words shown to users: labels, messages, onboarding text, error wording.

**Keep design and functionality apart**

- UI lives in its own module(s), for example `ui/`. Logic modules contain no styling, layout, markup or user-facing text.
- Logic modules return data, not display strings. Formatting for display, such as dates, currency or pluralization, happens in the UI layer.
- The UI calls logic only through public interfaces. Every logic module must run and be tested without any UI.
- Design tokens and style files (colors, fonts, spacing scales) live in one place. Agents edit them only on the owner's explicit instruction.

**What agents do with UI**

- Implement the owner's design exactly as specified. Where the spec is silent, ask; do not fill the gap.
- Connect UI elements the owner has defined to the logic behind them.
- If functionality must be usable before the owner has designed its UI, build a placeholder. Keep it to the absolute minimum: the framework's default, unstyled elements and only the controls the function needs. Spend no tokens on its look, layout or wording. Use no images, icons or other assets in it (see "No AI-generated assets" below). Mark it `PLACEHOLDER: not designed`. List each placeholder in your report.

**How to raise design questions.** Do not use the options table, and do not propose designs, mockups or examples of style. Instead, state the functional needs the design must cover:

```markdown
### Design input needed: invoice list screen
Data available: invoice number, customer, total, status, due date
Actions it must support: filter by status, mark paid, open one invoice
States to cover: empty list, loading, load failed, 1,000+ invoices
Placeholder in place: yes (ui/invoices/list_placeholder.tsx)
```

## No AI-generated assets

Never use AI-generated assets anywhere in the project. Assets are images, icons, illustrations, logos, photos, textures, audio, video, fonts, 3D models and animations.

- Do not generate assets, ask another tool or model to generate them, or add ones generated elsewhere.
- Code an agent writes to draw an asset (SVG paths, canvas drawing, CSS art) counts as an AI-generated asset.
- Assets come only from the owner. Do not download stock or third-party assets either: choosing assets is design.
- Where an asset is missing, leave the slot empty or use the framework's default element, mark it `PLACEHOLDER: not designed`, and list it in your report. Never fill it with a stand-in.
- Tests that need a file use the smallest valid file built in the test (for example a 1x1 pixel image), never a picture.
- If you find an asset whose origin is unclear, do not use it, change it or delete it. List it in your report.
- Words shown to users are design too (see above): agents do not write them.
