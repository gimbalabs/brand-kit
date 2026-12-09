# Gimbalabs Public Brand Kit & Visual Identity System

**Season 7 (2026) Approved Community Deliverable**
**Steward:** Jethro Adebisi (`@adebisijethro`) · **Web Collaboration:** Newman Lanier (`@Newman5`) & Gimbalabs Contributors
**Licences:** `CC BY-SA 4.0` (assets, templates, brand guides) · `MIT` (web portal & design tokens) · `SIL OFL 1.1` (bundled `Geist` & `Geist Mono` fonts only; `Cera Pro` governed separately by TypeMates Desktop + Web Licence)

---

## Quick Start

- **Machine-Readable Brand Guidelines (Markdown):** [`docs/BRAND_GUIDELINES.md`](docs/BRAND_GUIDELINES.md) · [`tokens/brand-manifest.json`](tokens/brand-manifest.json) · [`tokens/tokens.css`](tokens/tokens.css) · [`tokens/tokens.json`](tokens/tokens.json)
- **Download Everything at Once:** [Download `gimbalabs/brand-kit` (.zip)](https://github.com/gimbalabs/brand-kit/archive/refs/heads/main.zip)
- **Read the Interactive Brand & Writing Guide (37 Pages):** [`guide/Gimbalabs-Brand-Guide.pdf`](guide/Gimbalabs-Brand-Guide.pdf)
- **Read the Quick Cheat Sheet (5 Pages):** [`guide/Gimbalabs-Cheat-Sheet.pdf`](guide/Gimbalabs-Cheat-Sheet.pdf)
- **Season 7 Proposal:** [Gimbalabs Public Brand Kit Proposal](https://github.com/gimbalabs/season7-2026/blob/main/proposals/public-brand-kit/Gimbalabs_Public_Brand_Kit_Proposal.md)
- **Launch the Interactive Brand Kit Web Portal Locally:**
  ```bash
  python3 -m http.server 8080
  # Open http://localhost:8080/web/
  ```
  *(Includes one-click SVG/PNG downloads, click-to-copy hex/CSS tokens, interactive dark/light/alpha animated logo previewer, and the **in-browser Open Spaces Event Card Customizer**.)*

---

## Clean Folder & Short-Filename Architecture

Folders carry the category and format so every filename stays short and scannable:

```text
brand-kit/
├── logos/
│   ├── horizontal/{svg,png-1024,png-2048}/  # dark-bg, light-bg, light-aa, bright-navy, teal, teal-dark, navy, white, black
│   ├── stacked/{svg,png-1024,png-2048}/     # dark-bg, light-bg, navy, white
│   ├── marks/{svg,png-512,png-1024}/        # teal, teal-dark, deep-teal, navy, white, black
│   ├── founding-2021/{svg,png}/             # Verbatim 2021 RGB masters (logo-*, mark-*)
│   └── print/{eps-cmyk,eps-pantone,jpg-300dpi,tiff-300dpi}/  # Print CMYK + Pantone 3262/3272 C & U masters
├── badges/
│   ├── endorsement/{svg,png}/               # dark.*, light.*
│   └── avatars/{svg,png}/                   # dark.*, light.*
├── animations/
│   ├── svg/                                 # mark-once, mark-loop, mark-light, tech-once, tech-loop, logo-once, logo-loop, logo-light
│   ├── mp4/                                 # mark-dark, mark-light, tech, logo-dark, logo-light, sting-dark, sting-light (1080p 60fps)
│   ├── webm-alpha/                          # mark, tech, logo, sting (VP9 transparent overlays)
│   ├── mov-alpha/                           # mark, tech, logo, sting (lossless QuickTime ARGB alpha)
│   └── gif/                                 # mark-alpha, mark-dark, tech-alpha, logo-alpha, logo-dark, sting
├── powerpoint/                              # 01-keynote-dark.pptx .. 05-spectrum-pitch.pptx, slide-deck.pdf, previews/, svg-slides/
├── guide/                                   # Gimbalabs-Brand-Guide.pdf (clickable Overview), Gimbalabs-Cheat-Sheet.pdf, Colour-Range-2021.pdf
├── tokens/                                  # tokens.css, tokens.json, tailwind.preset.js
├── icons/{regular,duotone}/                 # Official Phosphor Icons (MIT) 24x24 SVGs across 5 brand colourways
├── fonts/                                   # Open SIL OFL 1.1 Geist/ & GeistMono/ + Cera-Pro-License-Note.md
├── media/{photos,backgrounds}/              # Open Spaces Zoom/Discord photos & 1:1 lattice dark/light/spectrum/nocturnal surfaces
├── templates/{event-cards,banners,business-card,id-card,figma}/  # Ready-to-edit Figma SVGs, contributor cards & previews
├── mockups/                                 # 6 high-resolution portfolio boards (01-bento.png .. 06-powerpoint.png)
├── web/                                     # Self-contained Public Brand Kit Web Portal (index.html, styles.css, app.js)
├── docs/                                    # BRAND_GUIDELINES.md (machine-readable), DECISIONS.md, DESIGN.md, TIMED_TEST_AND_SURVEY_KIT.md
└── LICENSE.md                               # CC BY-SA 4.0, MIT, SIL OFL 1.1 & trademark policy
```

---

## Essential Brand Rules at a Glance

1. **Spelling:** Always write **`Gimbalabs`** in prose and titles (one word, capital `G`, lowercase `l`). Never write `GimbaLabs` or `Gimba Labs`.
2. **Dark vs. Light Logos (`GIL_Colour Range` Official Pairing):**
   - On dark backgrounds (`#070E2B` / `#001E64`): use **`logos/horizontal/svg/dark-bg.svg`** (`Turquoise L #00DCC8` mark + `#FFFFFF` logotype).
   - On white or Editorial Paper (`#F8F7F2`): use **`logos/horizontal/svg/light-bg.svg`** (`Turquoise D #00C3B4` mark + `Dark-Blue #001E64` logotype) — or **`light-aa.svg`** (`#007A6E`: `5.24:1` on white, `4.88:1` on paper) for WCAG AA contrast.
3. **Clear Space & Minimum Size:** Keep at least **`0.5×` mark width** clear on all sides; never reproduce the Hexagon `g` mark smaller than **`24px` (`8mm`)** tall.
4. **Typography Pairing (`Cera Pro` + `Geist` + `Geist Mono`):** `Cera Pro` is named first in CSS stacks and baked as outlines in all SVG logos (see `fonts/Cera-Pro-License-Note.md`), paired with open-licensed `Geist` and `Geist Mono` (`SIL OFL 1.1`).
