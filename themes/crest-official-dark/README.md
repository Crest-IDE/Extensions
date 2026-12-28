# Crest Official Dark

The official dark theme for Crest IDE, following the editor's built-in
Dark palette (`DarkCrestColors` in the Crest codebase) with a matching
syntax token palette.

## Palette

- Editor background `#1E1E1E`, foreground `#CCCCCC`
- Surfaces: sidebar/widget `#252526`, headers/tabs `#2D2D2D`,
  activity bar `#181818`
- Accent `#007ACC` (buttons, focus border, status bar), hover `#0062A3`
- Links and list highlights `#3794FF`
- Selection `#04395E`, hover `#2A2D2E`, borders `#333333`
- Full ANSI terminal palette (black `#000000` through bright white
  `#FFFFFF`), matching the built-in dark terminal colors

Syntax token colors follow the familiar dark-editor palette: comments
`#6A9955`, keywords `#569CD6`, strings `#CE9178`, numbers `#B5CEA8`,
functions `#DCDCAA`, variables `#9CDCFE`, types `#4EC9B0`.

## Installation

In Crest IDE, install this extension from the Crest Extensions
Registry, or locally via **Extensions → ⋮ → Install from Local…** and
select the `.cpm` file. The theme then appears in the theme picker as
"Crest Official Dark".

## Notes

- Declarative theme only — no code, no capabilities requested.
- Package icon: `icon.png` (the Crest app icon).
- Theme definition: `themes/crest-dark.json` (VS Code-compatible
  `colors` + `tokenColors`, as consumed by Crest's
  `ThemeContributionApplier`).

## License

MIT — see the repository `LICENSE`. Theme colors follow Crest IDE's
built-in palette.

## Changelog

- **1.1.0** — Added this README and the package icon.
- **1.0.0** — Initial release.
