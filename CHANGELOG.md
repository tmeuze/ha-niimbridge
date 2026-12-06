# Changelog

All notable changes to NiimBridge, newest first. Versions follow [Semantic Versioning](https://semver.org). Wrong turns and fixes stay in the record.

Pull request and commit links, and the entries marked "added later", were filled in on 2026-12-05 from the git history. The rest of each released section was written for that release.

## [Unreleased]

Documentation and testing only. The integration's code is unchanged since 0.4.0.

### Changed

- CI runs on `actions/checkout` v7 (was v4) and `actions/setup-python` v7 (was v5), because the old versions run on a deprecated Node runtime. Not a security fix. ([#6](https://github.com/tmeuze/ha-niimbridge/pull/6), `2920d20`)
- Dependabot now proposes GitHub Actions updates, after a seven day wait, so new releases have time to be pulled if they are bad. ([#6](https://github.com/tmeuze/ha-niimbridge/pull/6), `2920d20`)

### Fixed

- CI never installed Home Assistant, so the bridge tests (lookup, routing and label settings) were skipped there. It now installs the latest release and runs them, plus a new check that the modules import. ([#7](https://github.com/tmeuze/ha-niimbridge/pull/7), `9eb093d`)

### Docs

- Changelog entries now have a type and a pull request or commit link, and entries that were missing were added. ([#8](https://github.com/tmeuze/ha-niimbridge/pull/8))
- README reorganised, with status and warranty at the top, a diagram of how a print travels, then getting started and reference, so a newcomer can find their way. Added notes on architecture, decisions, security, credits and current state. ([#6](https://github.com/tmeuze/ha-niimbridge/pull/6), `2920d20`)
- README explains that **Auto** label size falls back to the custom size after a Home Assistant restart, until hass-niimbot has read the roll again. ([#7](https://github.com/tmeuze/ha-niimbridge/pull/7), `9eb093d`)

## [0.4.0] - 2026-11-24

### Added

- **Routing by label size.** With several NiimBridge entries (one per printer), a request from HomeBox now goes to the entry whose label size matches the template's size (`X-Width-Mm` and `X-Height-Mm`, within 1 mm, orientation ignored). HomeBox only allows one print command, so this lets it serve several printers, with one template per label stock. ([#5](https://github.com/tmeuze/ha-niimbridge/pull/5), `551df6b`)

**To upgrade:** the command shown in Configure now includes those two headers. Copy it into `HBOX_LABEL_MAKER_PRINT_COMMAND` on the HomeBox server again, otherwise routing has nothing to match on and the receiving entry prints everything.

## [0.3.2] - 2026-11-23

### Changed

- Density and label type are now optional and default to "printer default": they are only sent to `niimbot.print` when set. On a D110-M, sending density 3 and label type 1 made hass-niimbot fail ("No response for request 0xe3"); the same label without them printed. **To upgrade:** existing entries keep their saved values, so open Configure and set density to 0 and label type to Printer default. ([#4](https://github.com/tmeuze/ha-niimbridge/pull/4), `549aa6d`)
- New **Auto** label size reads the loaded roll's size from hass-niimbot's Cloud Label Info sensor (needs "Fetch Label Info Online" in the Niimbot integration and an RFID roll), falling back to the custom size. ([#4](https://github.com/tmeuze/ha-niimbridge/pull/4), `549aa6d`)
- README: label details from the printer, multiple printers, and troubleshooting for the errors above. ([#4](https://github.com/tmeuze/ha-niimbridge/pull/4), `549aa6d`)

## [0.3.1] - 2026-11-20

### Fixed

- The Label preview image entity updated from a worker thread, which Home Assistant logged as an error and which stopped the preview refreshing. The update handler now runs in the event loop. ([#3](https://github.com/tmeuze/ha-niimbridge/pull/3), `93cf552`)
- Debug logging shows whether the HomeBox lookup found the item. ([#3](https://github.com/tmeuze/ha-niimbridge/pull/3), `93cf552`)

## [0.3.0] - 2026-11-20

Adapts NiimBridge to HomeBox v0.27, which replaced the built-in label with label templates.

### Added

- Starter HomeBox label templates (`homebox-templates/`, Import JSON) for 40x12, 30x15 and 50x30 mm labels at 203 DPI, and `scripts/make_homebox_template.py` to generate other sizes. ([#2](https://github.com/tmeuze/ha-niimbridge/pull/2), `b8a4f2c`)
- Text mode looks the item up through the HomeBox integration for Home Assistant (when installed) from the `X-URL` header, because HomeBox's print command no longer passes the asset ID or location. ([#2](https://github.com/tmeuze/ha-niimbridge/pull/2), `b8a4f2c`)
- `Floor | Location` row with the floor inverted: a location such as `L1 Kitchen` is split at its first word when it looks like a floor code. `floor` is also accepted by JSON and `niimbridge.print_label`. ([#2](https://github.com/tmeuze/ha-niimbridge/pull/2), `b8a4f2c`)
- Image mode reads `X-Width-Mm`, `X-Height-Mm` and `X-Copies` headers, so the label size and copy count come from HomeBox. ([#2](https://github.com/tmeuze/ha-niimbridge/pull/2), `b8a4f2c`)
- README rewritten around HomeBox's documented template and print-command setup, with troubleshooting. ([#2](https://github.com/tmeuze/ha-niimbridge/pull/2), `b8a4f2c`)

### Changed

- Default font is bold DejaVu Sans Mono (the asset ID uses the regular weight), for legibility at 1-bit on small labels. ([#2](https://github.com/tmeuze/ha-niimbridge/pull/2), `b8a4f2c`)
- The Configure dialog shows the new print command (`X-URL` and `X-Copies` headers). ([#2](https://github.com/tmeuze/ha-niimbridge/pull/2), `b8a4f2c`)

### Fixed

- Images are converted with a plain threshold instead of Pillow's default dithering, which turned anti-aliased text and thin rules into speckle. ([#2](https://github.com/tmeuze/ha-niimbridge/pull/2), `b8a4f2c`)

## [0.2.0] - 2026-11-01

### Changed

- New standard label layout: asset ID in a small monospace font (white on black, right-aligned), the area name with a thin separator rule below it, then the item name with the area name removed. The asset ID and area shrink to fit on one line; the item name wraps when long. No "Location:" style keys. ([#1](https://github.com/tmeuze/ha-niimbridge/pull/1), `f5cc9c7`)
- The webhook accepts HomeBox label text (`text/plain` with `X-Title` and `X-URL` headers) so NiimBridge draws the label itself. The PNG input still works. ([#1](https://github.com/tmeuze/ha-niimbridge/pull/1), `f5cc9c7`)
- JSON and `niimbridge.print_label` accept `area` (alias `location`); `name` is optional when `asset_id` is set. ([#1](https://github.com/tmeuze/ha-niimbridge/pull/1), `f5cc9c7`)
- Bundles DejaVu Sans Mono (see `fonts/LICENSE_DEJAVU.txt`). ([#1](https://github.com/tmeuze/ha-niimbridge/pull/1), `f5cc9c7`)
- Added later: repository links updated after the repository was renamed to `ha-niimbridge`. ([`dbaaa42`](https://github.com/tmeuze/ha-niimbridge/commit/dbaaa42))

## [0.1.0] - 2026-10-06

### Added

- Webhook input that accepts HomeBox's label PNG, a raw PNG body, or JSON. ([`3c707bf`](https://github.com/tmeuze/ha-niimbridge/commit/3c707bf))
- Optional MQTT inputs (PNG and JSON topics). ([`3c707bf`](https://github.com/tmeuze/ha-niimbridge/commit/3c707bf))
- Standard label layout (QR code, name, asset ID, location) with label-size presets, rotation, density, label type, copies, font, font size and QR size options. ([`3c707bf`](https://github.com/tmeuze/ha-niimbridge/commit/3c707bf), [`1ecec7d`](https://github.com/tmeuze/ha-niimbridge/commit/1ecec7d))
- Label preview image entity. ([`3c707bf`](https://github.com/tmeuze/ha-niimbridge/commit/3c707bf))
- `niimbridge.print_label` service. ([`3c707bf`](https://github.com/tmeuze/ha-niimbridge/commit/3c707bf))
- Prints through the hass-niimbot `niimbot.print` service; replies to the webhook immediately and prints in the background. ([`3c707bf`](https://github.com/tmeuze/ha-niimbridge/commit/3c707bf), [`9a36ffe`](https://github.com/tmeuze/ha-niimbridge/commit/9a36ffe))
- Added later: the Configure dialog shows the webhook URL, and the README explains webhook setup, because the URL was otherwise hard to find. ([`e8d3054`](https://github.com/tmeuze/ha-niimbridge/commit/e8d3054))
- Added later: incoming webhook requests are logged at debug level, to help trace prints that did not arrive. ([`49a378d`](https://github.com/tmeuze/ha-niimbridge/commit/49a378d))
- Added later: brand icons, HACS and hassfest validation, tests and this changelog, to prepare for HACS. ([`b1ffc54`](https://github.com/tmeuze/ha-niimbridge/commit/b1ffc54), [`f81e5a0`](https://github.com/tmeuze/ha-niimbridge/commit/f81e5a0))

### Fixed

- Added later: the HomeBox print command uses `wget`, because the HomeBox image has no `curl`. ([`6acf1dc`](https://github.com/tmeuze/ha-niimbridge/commit/6acf1dc))

[Unreleased]: https://github.com/tmeuze/ha-niimbridge/compare/v0.4.0...main
[0.4.0]: https://github.com/tmeuze/ha-niimbridge/compare/v0.3.2...v0.4.0
[0.3.2]: https://github.com/tmeuze/ha-niimbridge/compare/v0.3.1...v0.3.2
[0.3.1]: https://github.com/tmeuze/ha-niimbridge/compare/v0.3.0...v0.3.1
[0.3.0]: https://github.com/tmeuze/ha-niimbridge/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/tmeuze/ha-niimbridge/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/tmeuze/ha-niimbridge/releases/tag/v0.1.0
