# Crest Extensions (Official)

Official first-party extensions for [Crest IDE](https://github.com/Crest-IDE/Crest-IDE),
packaged as `.cpm` files and listed in the [Crest Extensions Registry](https://github.com/Crest-IDE/Extensions-Registry).

## Extensions

### Crest Official Dark (`crest.official-dark`)

The official dark theme for Crest IDE, following the editor's built-in Dark
palette (`DarkCrestColors` in the Crest codebase: `#1E1E1E` surfaces,
`#007ACC` accent, `#3794FF` links, full ANSI terminal palette) with a matching
syntax token palette.

- Declarative theme only — no code, no capabilities requested.
- Manifest: `themes/crest-official-dark/extension.json`
- Theme file: `themes/crest-official-dark/themes/crest-dark.json`
  (VS Code-compatible `colors` + `tokenColors`, as consumed by Crest's
  `ThemeContributionApplier`)

## Building a `.cpm`

```
python3 scripts/build-cpm.py
```

Produces a deterministic (reproducible) ZIP at
`dist/<id>-<version>.cpm`. Latest build:

- `crest.official-dark-1.0.0.cpm`
- SHA-256: `df95d6fe580555c31a05f05abee8fc82201b5617ce9d0adf683e4607dd62899c`
- Size: 1753 bytes

CI (`.github/workflows/validate.yml`) rebuilds and uploads the package as a
workflow artifact on every push/PR. Releases are published manually from
those reproducible builds.

## Installing locally

In Crest IDE: **Extensions → ⋮ → Install from Local…**, then pick the `.cpm`
file. The theme then appears in the theme picker as “Crest Official Dark”.

## Registry listing

To list `crest.official-dark` in the [Crest Extensions Registry](https://crest-ide.github.io/Extensions-Registry/),
add `registry/crest.official-dark.json` there with:

```json
{
  "registrySchemaVersion": 1,
  "id": "crest.official-dark",
  "name": "Crest Official Dark",
  "publisher": "crest-ide",
  "description": "The official dark theme for Crest IDE, following the editor's built-in Dark palette.",
  "category": "theme",
  "tags": ["dark", "official", "theme"],
  "license": "MIT",
  "repository": "https://github.com/Crest-IDE/Extensions",
  "homepage": "https://github.com/Crest-IDE/Extensions/tree/main/themes/crest-official-dark",
  "yanked": false,
  "versions": [
    {
      "version": "1.0.0",
      "publishedAt": "2026-12-27T00:00:00Z",
      "downloadUrl": "https://github.com/Crest-IDE/Extensions/releases/download/v1.0.0/crest.official-dark-1.0.0.cpm",
      "sha256": "df95d6fe580555c31a05f05abee8fc82201b5617ce9d0adf683e4607dd62899c",
      "sizeBytes": 1753,
      "manifestSchemaVersion": 1,
      "capabilities": [],
      "minCrestVersion": "0.2.3",
      "maxCrestVersion": null,
      "changelogUrl": "https://github.com/Crest-IDE/Extensions/releases/tag/v1.0.0",
      "yanked": false
    }
  ]
}
```

Notes for maintainers:

- Publish the GitHub Release **first** (tag `v1.0.0`, asset
  `crest.official-dark-1.0.0.cpm` built by `scripts/build-cpm.py` — the
  SHA-256 above is reproducible from this source tree), then open the
  registry PR.
- The `crest.*` namespace is reserved for official extensions: registry CI
  only allows new `crest.*` entries from a **same-repository branch** of
  `Extensions-Registry` (or a maintainer dispatch), so open that PR from a
  branch inside `Extensions-Registry`, not as a cross-repo fork PR.

## License

MIT — see [LICENSE](LICENSE). Theme colors follow Crest IDE’s built-in palette.
