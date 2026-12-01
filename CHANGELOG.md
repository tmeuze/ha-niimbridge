# Changelog

All notable changes to NiimBridge, newest first. Versions follow [Semantic Versioning](https://semver.org). Wrong turns and fixes stay in the record.

## [Unreleased]

### Changed

- README reorganised: status and warranty at the top, a diagram of how a print travels, getting started, then the reference sections. Wording simplified throughout.
- README explains that **Auto** label size falls back to the custom size after a Home Assistant restart, until hass-niimbot has read the roll again.

### Fixed

- CI never installed Home Assistant, so the bridge tests (lookup, routing and label settings) were skipped there. It now installs the latest release and runs them, plus a new check that the modules import.


## [0.4.0] - 2026-11-24

### Added

- **Routing by label size.** With several NiimBridge entries (one per printer), a request from HomeBox now goes to the entry whose label size matches the template's size (`X-Width-Mm` and `X-Height-Mm`, within 1 mm, orientation ignored). HomeBox only allows one print command, so this lets it serve several printers, with one template per label stock.

**To upgrade:** the command shown in Configure now includes those two headers. Copy it into `HBOX_LABEL_MAKER_PRINT_COMMAND` on the HomeBox server again, otherwise routing has nothing to match on and the receiving entry prints everything.

## [0.3.2] - 2026-11-23

### Changed

- Density and label type are now optional and default to "printer default": they are only sent to `niimbot.print` when set. On a D110-M, sending density 3 and label type 1 made hass-niimbot fail ("No response for request 0xe3"); the same label without them printed. **To upgrade:** existing entries keep their saved values, so open Configure and set density to 0 and label type to Printer default.
- New **Auto** label size reads the loaded roll's size from hass-niimbot's Cloud Label Info sensor (needs "Fetch Label Info Online" in the Niimbot integration and an RFID roll), falling back to the custom size.
- README: label details from the printer, multiple printers, and troubleshooting for the errors above.

## [0.3.1] - 2026-11-20

### Fixed

- The Label preview image entity updated from a worker thread, which Home Assistant logged as an error and which stopped the preview refreshing. The update handler now runs in the event loop.
- Debug logging shows whether the HomeBox lookup found the item.

## [0.3.0] - 2026-11-20

Adapts NiimBridge to HomeBox v0.27, which replaced the built-in label with label templates.

### Added

- Starter HomeBox label templates (`homebox-templates/`, Import JSON) for 40x12, 30x15 and 50x30 mm labels at 203 DPI, and `scripts/make_homebox_template.py` to generate other sizes.
- Text mode looks the item up through the HomeBox integration for Home Assistant (when installed) from the `X-URL` header, because HomeBox's print command no longer passes the asset ID or location.
- `Floor | Location` row with the floor inverted: a location such as `L1 Kitchen` is split at its first word when it looks like a floor code. `floor` is also accepted by JSON and `niimbridge.print_label`.
- Image mode reads `X-Width-Mm`, `X-Height-Mm` and `X-Copies` headers, so the label size and copy count come from HomeBox.
- README rewritten around HomeBox's documented template and print-command setup, with troubleshooting.

### Changed

- Default font is bold DejaVu Sans Mono (the asset ID uses the regular weight), for legibility at 1-bit on small labels.
- The Configure dialog shows the new print command (`X-URL` and `X-Copies` headers).

### Fixed

- Images are converted with a plain threshold instead of Pillow's default dithering, which turned anti-aliased text and thin rules into speckle.

## [0.2.0] - 2026-11-01

### Changed

- New standard label layout: asset ID in a small monospace font (white on black, right-aligned), the area name with a thin separator rule below it, then the item name with the area name removed. The asset ID and area shrink to fit on one line; the item name wraps when long. No "Location:" style keys.
- The webhook accepts HomeBox label text (`text/plain` with `X-Title` and `X-URL` headers) so NiimBridge draws the label itself. The PNG input still works.
- JSON and `niimbridge.print_label` accept `area` (alias `location`); `name` is optional when `asset_id` is set.
- Bundles DejaVu Sans Mono (see `fonts/LICENSE_DEJAVU.txt`).

## [0.1.0] - 2026-10-06

### Added

- Webhook input that accepts HomeBox's label PNG, a raw PNG body, or JSON.
- Optional MQTT inputs (PNG and JSON topics).
- Standard label layout (QR code, name, asset ID, location) with label-size presets, rotation, density, label type, copies, font, font size and QR size options.
- Label preview image entity.
- `niimbridge.print_label` service.
- Prints through the hass-niimbot `niimbot.print` service; replies to the webhook immediately and prints in the background.
