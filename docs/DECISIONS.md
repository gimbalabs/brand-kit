# Gimbalabs Official Brand Decisions Record (`DECISIONS.md`)

**Season 7 (2026) — Public Brand Kit & Visual Identity System**
**Steward:** Jethro Adebisi (`@adebisijethro`), in collaboration with Newman Lanier (`@Newman5`) and the Gimbalabs Community
**Status:** Consented ("Good enough for now, safe enough to try")

---

## Purpose & Scope Boundary

**Gimbalabs Primary Driver:**
> *To provide open, replicable safe spaces to learn, to explore, and to empower individuals and organizations anywhere so that we can solve meaningful problems.*

Prior to Season 7, Gimbalabs brand assets were scattered across `gimbalabs.com`, Discord, Dandelion, Plutus PBL, and GitHub without an official public vector portal, documented colour contrast verification, or open community typography companions. Consistent with the Season 7 proposal ([`Gimbalabs_Public_Brand_Kit_Proposal.md`](../../proposals/public-brand-kit/Gimbalabs_Public_Brand_Kit_Proposal.md)), this kit **documents and organizes Gimbalabs' existing brand rather than redesigning it**, and **remains distinct from the concurrent `gimbalabs.com` website update** while providing machine-readable tokens (`tokens/`), structured guidelines (`docs/BRAND_GUIDELINES.md`), and vectors (`logos/`) for the website to consume as source of truth.

---

## Brand Provenance: Documented Standard vs. Season 7 Additions

| Area | Existing Gimbalabs Brand Standard (`2021–2026`) | Season 7 Practical Additions (Labeled Clearly) |
|---|---|---|
| **Logos & Print** | 24-vertex Hexagon `g` + outlined `Cera Pro` logotype (`Basicelements_Color_Logo+Logotype_210411`), 2021 RGB, CMYK & Pantone `3262`/`3272` masters. | Normalized short-named `SVG`/`PNG` packs, `0.5×W` clear-space spec, `1:1` honeycomb alignment rule (`R = mark_h × 0.25125`), and **Endorsement Badges**. |
| **Colours** | `turquoise L` (`#00DCC8`), `turquoise D` (`#00C3B4`), `dark-blue` (`#001E64`), `white` (`#FFFFFF`), `violett` (`#9600FF`), `blue` (`#0000FF`), `dark-violett` (`#500064`), Spectrum & Nocturnal gradients. | **Accessible Deep Teal (`#007A6E`)** deepened specifically to pass WCAG 2.1 AA on both White (`5.24:1`) and Editorial Paper (`4.88:1`); standardized `Abyss Navy` (`#070E2B`) & `Editorial Paper` (`#F8F7F2`). |
| **Typography** | `Cera Pro` (TypeMates Desktop + Web Licence) as default display/brand sans on `gimbalabs.com` and in baked SVG logo outlines. | Open-licensed **`Geist`** & **`Geist Mono`** (`SIL OFL 1.1`) bundled freely for community slides, docs, Figma, and public contributors. |
| **Icons, Media & Docs** | Existing program visuals, web portal needs, and community documentation practices. | **`Phosphor Icons`** (`Regular` & `Duotone`, `MIT`, `phosphoricons.com`), Open Spaces Zoom/Discord media, PowerPoint/Figma templates, Brand Guide PDF, and machine-readable JSON/CSS/Markdown specs. |

---

## 1. Official Name & Spelling

- **Prose & Titles:** Always write **`Gimbalabs`** (capital `G`, lowercase `l`, single word).
- **Wordmark Geometry:** Always set in **all-lowercase `gimbalabs`** inside the official horizontal and stacked logo lockups.
- **Retired Variants:** Never write `GimbaLabs` (camelCase), `Gimba Labs` (two words), or `Gimbal Labs`.

---

## 2. Canonical Logo & Logotype Geometry (`2021-04-11` Founding Masters)

- **Authoritative Source of Truth:** Directly anchored to the founding Gimbalabs Basic Elements archive (`Basicelements_Color_Logo+Logotype_210411` — `1080×400` lockup and `400×450` mark in RGB, plus CMYK and Pantone `.EPS`/`.TIF` print masters preserved in `logos/founding-2021/` and `logos/print/`).
- **Construction:** A single continuous 24-vertex straight-edged ribbon polygon built on a 60° flat-top double-hexagon grid.
- **1:1 Honeycomb Lattice Alignment Rule:** Lock grid circumradius to `R = mark_h × 0.25125` with `cell(0,0)` wrapping the upper hexagonal bowl and `cell(0,1)` wrapping the lower descender loop.

---

## 3. Official Colour System, Founding Gradients & Exact WCAG 2.1 Verification

| Role | Official Name / Token | HEX | RGB | CMYK / Pantone (`SC-C` / `SC-U`) | Usage & Exact WCAG 2.1 Rule |
|---|---|---|---|---|---|
| **Primary (Dark Grounds)** | **`gimbalabs turquoise L`** (`--gl-teal`) | `#00DCC8` | `0, 220, 200` | `75/0/40/0` · **PMS 3262 C / U** | Primary mark & accent on dark grounds (`10.91:1` AAA on `#070E2B`; `8.81:1` AAA on `#001E64`). |
| **Primary (Light Grounds)** | **`gimbalabs turquoise D`** (`--gl-turquoise-d`) | `#00C3B4` | `0, 195, 180` | `85/0/50/0` · **PMS 3272 C / U** | Official light-surface logo mark (`2.22:1` on `#FFFFFF`); pair with `#007A6E` for small body links. |
| **Primary (Dark Ink / Surface)** | **`gimbalabs dark-blue`** (`--gl-dark-blue`) | `#001E64` | `0, 30, 100` | `100/95/5/40` · **PMS 2757 C / 2758 U** | Founding dark-blue surface and light-ground logotype (`15.33:1` AAA on `#FFFFFF`; `14.29:1` AAA on `#F8F7F2`). |
| **Primary (White)** | **`gimbalabs white`** (`--gl-white`) | `#FFFFFF` | `255, 255, 255` | `0/0/0/0` | Pure white canvas & dark-ground wordmark (`18.97:1` AAA on `#070E2B`). |
| **Secondary / Gradient** | **`gimbalabs violett`** (`--gl-violett`) | `#9600FF` | `150, 0, 255` | `60/100/0/0` · **PMS 266 C / U** | Founding secondary violet & Spectrum start stop (`5.61:1` AA on `#FFFFFF`; `5.23:1` AA on `#F8F7F2`). |
| **Secondary / Gradient** | **`gimbalabs blue`** (`--gl-blue`) | `#0000FF` | `0, 0, 255` | `100/95/0/0` · **PMS Blue 072 C / U** | Founding electric blue & Spectrum end stop *(fixes the `00FF00` text typo in the 2021 PDF)*. |
| **Secondary / Gradient** | **`gimbalabs dark-violett`** (`--gl-dark-violett`) | `#500064` | `80, 0, 100` | `85/100/0/10` · **PMS 2617 C / 2627 U** | Nocturnal violet (`13.77:1` AAA with `#FFFFFF`). |
| **Official Gradients** | **Spectrum** / **Nocturnal** | `#9600FF→#00DCC8→#0000FF` / `#500064→#001E64` | — | — | Founding 3-stop & 2-stop official hexagon gradients. |
| **WCAG AA Small Text Teal** *(Addition)* | **Accessible Deep Teal** (`--gl-teal-deep`) | **`#007A6E`** | `0, 122, 110` | `93/22/58/15` · **PMS 3288 C / U** | Required for small body links & UI text (`5.24:1` AA on `#FFFFFF`; **`4.88:1` AA on Editorial Paper `#F8F7F2`** — deepened from `#008578` which measured `4.23:1` on Paper). |
| **Web Surfaces** *(Addition)* | **Abyss Navy / Editorial Paper** | `#070E2B` / `#F8F7F2` | `7,14,43` / `248,247,242` | — | Hero dark stage (`#070E2B`) and warm reading surface (`#F8F7F2`, `16.64:1` AAA with `#0F172A`). |

---

## 4. Official Typography Pairing & Font Licensing

- **Default Primary Brand Typeface (`--gl-font-display` / `--gl-font-sans`):** **`Cera Pro`** (TypeMates). Gimbalabs has located the **TypeMates Desktop + Web Licence (v3.0)** covering both desktop applications and `@font-face` web use; verification of the **original purchase invoice** remains open to confirm the licensee name, authorized desktop seat count, and monthly web pageview limit. Per Section 2 of the EULA, commercial `Cera Pro` font binaries are never included in public repositories or public `.zip` downloads; all SVG/EPS logos bake the `gimbalabs` logotype geometry into vector paths.
- **Open Companion Fonts (`SIL OFL 1.1` — applies to Geist & Geist Mono only):** **`Geist`** (`Light 300` – `ExtraBold 800`) and **`Geist Mono`** (`Regular 400` – `Bold 700`) are bundled freely in `fonts/` as open-licensed companions for documentation, Figma, slide templates, code blocks, and community contributors.
- **Official Iconography System (`MIT License`):** **`Phosphor Icons`** (`phosphoricons.com`), curated across `Regular` and `Duotone` weights in `icons/`.

---

## 5. Organizational Classifications & Ecosystem Architecture

1. **Core Gimbalabs Programs & Publications:**
   - **Gimbalabs Open Spaces:** Weekly participatory community & governance sessions (`gimbalabs.com/calendar`).
   - **Project-Based Learning (`Plutus PBL` / `Aiken PBL`):** Hands-on developer curricula built on Student Learning Targets (`SLT`).
   - **Dandelion (`dandelion.link`):** Community-operated decentralized Cardano API & node infrastructure initiative.
   - **Piece of Pie:** Community hackathon and yearbook publication showcasing builder work across the ecosystem.
2. **Originated / Incubated Independent Platforms:**
   - **Andamio:** Learning and contribution platform that originated from Gimbalabs PBL work and now operates independently with its own brand identity.
3. **Independent Ecosystem Collaborators & Partners:**
   - **Mesh (`MeshJS`)** and independent Cardano developer groups: Distinct open-source community projects and collaborators interacting with Gimbalabs through shared tooling and standards (never classified as Gimbalabs subsidiaries or spin-outs).
