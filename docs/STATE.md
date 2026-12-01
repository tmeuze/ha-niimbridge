# Where this got to

Working notes for NiimBridge. Delete this file once the open items below
have been confirmed on real hardware, since from then on the changelog and
README carry the story.

**Last updated:** 2026-12-01. The latest release is v0.4.0.

## What works

- Text mode, image mode and JSON all print on a D110-M through hass-niimbot.
  Verified by hand against a self-hosted HomeBox and Home Assistant.
  That test predates routing and the asset ID and
  location lookup.
- 34 tests pass against Home Assistant 2026.11.3. Until 2026-12-01, CI didn't
  install Home Assistant, so it skipped the bridge tests (lookup, routing and
  label settings) and ran only the rest.

## What isn't verified

- **A full print with the new layout and the HomeBox lookup.** The unit
  tests cover the lookup against a fake, not the live integration.
- **Routing between two real printers.** The D110-M and a B1 are available,
  but only fakes have been run.
- **The Auto label size on a live printer.** The sensor and attribute names
  NiimBridge reads match the hass-niimbot 4.4.3 source, but they haven't been
  checked against a live sensor (VERIFY).
- **hass-niimbot 4.4.x.** Printing was last tried by hand before these
  releases. The `niimbot.print` service file didn't change between 4.3.8 and
  4.4.3.
- **Density and label type on other models.** The failure on the D110-M is
  understood; a plain D110 and the B1 haven't been tried with the defaults.

## Things the user still has to do

- Update NiimBridge in HACS, restart Home Assistant, and set density to 0
  and label type to Printer default on existing entries.
- Put the current command from Configure into `HBOX_LABEL_MAKER_PRINT_COMMAND`
  on the HomeBox server. Routing needs the two size headers.
- Update hass-niimbot to 4.4.3.

## What the earlier notes got wrong

- HomeBox's print command was assumed to pass the asset ID and location
  (as the old built-in label did). From v0.27 it passes only the item name
  and URL, which is why text mode now does a lookup.
- The preview image was assumed safe to update from the print thread. Home
  Assistant logged an error and the preview stopped refreshing; fixed in
  0.3.1.

## Open

- Submitting to the default HACS repository list has not been started.
- Whether the NFC check-in work (a different project, ha-homebox) shares
  any code with this one. Probably not.
