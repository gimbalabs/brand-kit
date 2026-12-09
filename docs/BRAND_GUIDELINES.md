# Gimbalabs Brand & Writing Guidelines (Machine-Readable Source)

**Version:** Season 7 (2026) · Public Brand Kit  
**Structured Tokens:** [`tokens/tokens.css`](../tokens/tokens.css) · [`tokens/tokens.json`](../tokens/tokens.json) · [`tokens/tailwind.preset.js`](../tokens/tailwind.preset.js) · [`tokens/brand-manifest.json`](../tokens/brand-manifest.json)

---

## 1. Who We Are & Primary Driver

### Gimbalabs Primary Driver
> **To provide open, replicable safe spaces to learn, to explore, and to empower individuals and organizations anywhere so that we can solve meaningful problems.**

Gimbalabs funds and stewards experiments—not just activities. Every experimental proposal is designed to produce observable evidence, reusable open knowledge, and sustainable paths for builders and communities.

### Approved Organizational Classification
- **Core Gimbalabs Programs & Publications:**
  - **Open Spaces:** Weekly participatory community and governance sessions.
  - **Project-Based Learning (Plutus PBL / Aiken PBL):** Hands-on Cardano developer education curricula (`Learn by doing`).
  - **Dandelion (`dandelion.link`):** Community-operated decentralized Cardano API and node infrastructure initiative.
  - **Piece of Pie:** Community hackathon and yearbook storytelling publication.
- **Originated Independent Platforms:**
  - **Andamio:** Platform originated from Gimbalabs PBL work that now operates independently for learning, onboarding, and treasury contribution tracking.
- **Independent Ecosystem Collaborators & Partners:**
  - **Mesh (MeshJS)** and independent builder teams: Ecosystem open-source collaborators working alongside Gimbalabs (never misclassified as Gimbalabs subsidiaries or spin-outs).

---

## 2. Brand Provenance: Documented Standard vs. Season 7 Additions

| Layer | Documented Existing Brand (`2021–2026` Masters) | New Season 7 Additions & Practical Refinements |
|---|---|---|
| **Scope Boundary** | Brand Kit documents and packages Gimbalabs' existing identity—it does **not** redesign the brand and remains independent of the concurrent `gimbalabs.com` website update. | Exposes clean vectors, tokens, and Markdown/JSON specs (`tokens/`, `docs/BRAND_GUIDELINES.md`) so `gimbalabs.com` and contributors share a single source of truth. |
| **Logos & Geometry** | 24-vertex Hexagon `g` mark, outlined lowercase `Cera Pro` logotype, 2021 RGB/EPS/TIF/Pantone masters (`logos/founding-2021/`, `logos/print/`). | Normalized SVG/PNG exports, `0.5×W` clear-space guide, `1:1` honeycomb lattice rule (`R = mark_h * 0.25125`), and **Endorsement Badges** (`badges/`). |
| **Colours & Gradients** | `turquoise L` (`#00DCC8`), `turquoise D` (`#00C3B4`), `dark-blue` (`#001E64`), `white` (`#FFFFFF`), `violett` (`#9600FF`), `blue` (`#0000FF`), `dark-violett` (`#500064`), Spectrum & Nocturnal gradients. | **Accessible Deep Teal (`#007A6E`)** calibrated to pass WCAG AA on both White (`5.24:1`) and Editorial Paper (`4.88:1`); standardized `Abyss Navy` (`#070E2B`) & `Editorial Paper` (`#F8F7F2`). |
| **Typography** | `Cera Pro` (TypeMates) as default primary brand typeface on `gimbalabs.com` and in baked logotypes. | Open-licensed **`Geist`** & **`Geist Mono`** (`SIL OFL 1.1` — applies to Geist/Geist Mono only) as public community companions & fallbacks. |
| **Icons & Templates** | Informal PNGs and ad-hoc event flyers across Discord and repos. | Official **`Phosphor Icons`** (`Regular` & `Duotone`, `MIT`, `phosphoricons.com`) 24px SVGs, animated logo suite, 5 `.pptx` templates, Open Spaces Zoom/Discord photography, and Card Studio. |

---

## 3. Canonical Naming, Logo Rules & Placement

- **Prose Spelling:** Always **`Gimbalabs`** (single word, capital `G`, lowercase `l`). Never `GimbaLabs`, `Gimba Labs`, or `Gimbal Labs`.
- **Logotype Geometry:** Always lowercase `gimbalabs` inside the vector lockups; never retype or substitute the logotype.
- **Dark Surfaces (`#070E2B` / `#001E64`):** Use `logos/horizontal/svg/dark-bg.svg` (`#00DCC8` + `#FFFFFF`).
- **Light Surfaces (`#FFFFFF` / `#F8F7F2`):** Use `logos/horizontal/svg/light-bg.svg` (`#00C3B4` + `#001E64`) for brand lockups and `logos/horizontal/svg/light-aa.svg` (`#007A6E` + `#001E64`) when high-contrast AA mark fidelity is required.
- **Minimum Size:** `24px` (`8mm` print) mark height; maintain `0.5 × mark width` clear space on all sides.

---

## 4. Color System & Verified WCAG 2.1 Contrast Matrix

| Foreground | HEX | Background | Exact Ratio | Compliance & Approved Use |
|---|---|---|---|---|
| **Pure White** | `#FFFFFF` | Abyss Navy (`#070E2B`) | **`18.97 : 1`** | **AAA** — Dark-stage display & body copy |
| **Slate Ink** | `#0F172A` | Editorial Paper (`#F8F7F2`) | **`16.64 : 1`** | **AAA** — Long-form reading & documentation |
| **Dark-Blue** | `#001E64` | Pure White (`#FFFFFF`) | **`15.33 : 1`** | **AAA** — Light-surface headlines & logotype |
| **Dark-Blue** | `#001E64` | Editorial Paper (`#F8F7F2`) | **`14.29 : 1`** | **AAA** — Light-paper headers & UI chrome |
| **Pure White** | `#FFFFFF` | Dark-Violett (`#500064`) | **`13.77 : 1`** | **AAA** — Nocturnal gradient hero cards |
| **Turquoise L** | `#00DCC8` | Abyss Navy (`#070E2B`) | **`10.91 : 1`** | **AAA** — Primary dark-mode Hexagon `g` & accents |
| **Turquoise L** | `#00DCC8` | Dark-Blue (`#001E64`) | **`8.81 : 1`** | **AAA** — Secondary dark-blue surface accents |
| **Deep Teal (AA)** | `#007A6E` | Pure White (`#FFFFFF`) | **`5.24 : 1`** | **AA** — Body links, pills & interactive UI on white |
| **Deep Teal (AA)** | `#007A6E` | Editorial Paper (`#F8F7F2`) | **`4.88 : 1`** | **AA** — Body links & labels on warm paper *(deepened from `#008578`, which scored `4.23:1`)* |
| **Turquoise D** | `#00C3B4` | Pure White (`#FFFFFF`) | **`2.22 : 1`** | **Brand Mark Only** — Approved light mark; never small body text |
| **Turquoise L** | `#00DCC8` | Editorial Paper (`#F8F7F2`) | **`1.62 : 1`** | **FAIL** — Prohibited on white or paper surfaces |

---

## 5. Typography & Font Licensing Status

- **Default Primary Display & Brand Sans (`Cera Pro`):** Governed by the located **TypeMates Desktop + Web Licence (v3.0)** covering both desktop apps and `@font-face` web embedding. Original purchase invoice is still needed to establish the exact **licensee entity, authorized desktop user seats, and monthly pageview allowance**. Binary files (`.otf` / `.ttf` / `.woff2`) are intentionally omitted from the public repository and ZIP bundle; SVG logos use baked vector outlines.
- **Open Companion UI & Technical Typefaces (`Geist` & `Geist Mono`):** Bundled freely in `fonts/Geist/` and `fonts/GeistMono/`. The **SIL Open Font License 1.1 applies strictly to `Geist` and `Geist Mono`** (never to `Cera Pro`).
- **Standard CSS Stack:** `--gl-font-sans: 'Cera Pro', 'Geist', system-ui, -apple-system, sans-serif;` · `--gl-font-mono: 'Geist Mono', ui-monospace, SFMono-Regular, Menlo, monospace;`

---

## 6. Approved Boilerplate Descriptions (Flowing from Primary Driver)

- **100 Words (Grant Proposals & Press):** Guided by our Primary Driver—to provide open, replicable safe spaces to learn, explore, and empower individuals and organizations anywhere to solve meaningful problems—Gimbalabs operates as an open-source education and builder network in the Cardano ecosystem. Founded on learning by building real systems together, Gimbalabs stewards Project-Based Learning (PBL) curricula for Plutus and Aiken alongside weekly Open Spaces and the community-run Dandelion infrastructure initiative. Together with community publications like Piece of Pie, originated independent platforms like Andamio, and ecosystem partners across Cardano, we share reusable tools, knowledge, and governance experiments as open public goods.
- **50 Words (Partner Decks & Events):** Driven to provide open, replicable safe spaces for learning and problem-solving, Gimbalabs is a Cardano builder network and open-source ecosystem incubator. Through Project-Based Learning (PBL), decentralized Dandelion APIs, weekly Open Spaces, and community initiatives, we empower builders worldwide to collaborate, experiment, and ship resilient shared tools.
- **25 Words (Speaker & Footer Bio):** Gimbalabs provides open, replicable safe spaces to learn and build together through Cardano Project-Based Learning, Dandelion infrastructure, and weekly Open Spaces.
