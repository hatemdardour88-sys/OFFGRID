# OFFGRID design system

## Identity

**OFFGRID** is a communication tool designed around independence, resilient connectivity, and privacy. Its visual language should feel like field equipment refined into a calm, modern mobile product—not a terminal emulator, tactical-game HUD, or generic neon privacy app.

The interface must remain original to OFFGRID. Upstream BitChat layouts, names, logos, app icons, and illustrations are not OFFGRID assets.

## Palette

| Token | Hex | Use |
|---|---|---|
| Forest | `#14241D` | Main brand surface and dark-mode structure |
| Deep forest | `#0E1712` | Dark background |
| Sage | `#D9E5D8` | Primary dark-mode accent and highlighted controls |
| Muted olive | `#A8B49B` | Secondary emphasis, status and location accents |
| Warm stone | `#EAE6DA` | Light-mode background and warm neutral surfaces |
| Dark text | `#14241D` | Text on light surfaces |

Use semantic colors for success, warning, and destructive states only where they improve status clarity. Do not use bright blue, purple, or neon colors as brand accents.

## App icon

Use a deep forest square field with the sage open-corner node mark centered. Keep the mark large enough to survive small launcher sizes; do not include tiny text, fine grid lines, glow effects, or gradients that weaken legibility. Let iOS and Android apply their native icon masks.

## Symbol and wordmark

The OFFGRID symbol is an open-corner node mark: four separated corner strokes around a central point. It represents communication paths without a single central hub. Use it as a compact navigation mark and on small surfaces; pair it with the OFFGRID wordmark in onboarding, launch screens, and marketing assets. Do not use BitChat's icon or wordmark.

## Typography and layout

- Prefer a clean system sans-serif for primary interface text.
- Use monospaced type only for technical identifiers, short diagnostics, network data, and command entry.
- Keep conversation content highly readable; avoid making the whole chat transcript look like a terminal.
- Use restrained corner radii, clear spacing, and subtle separators.
- Prefer quiet surfaces over heavy borders and excessive glass effects.
- Animations should communicate state transitions, not decorate every interaction.

## Interaction language

- Connectivity state must be explicit: Offline, Nearby, Internet relay, Connecting, Queued, Delivered, and Read.
- Do not imply internet connectivity when only a local mesh link is available.
- Make location sharing visibly active and easy to stop.
- Keep security controls understandable without hiding important consequences.
- Both platforms should use the same terms and status meanings even where the native UI differs.

## Current overlay scope

`scripts/apply-offgrid-branding.py` currently applies:
- OFFGRID's semantic color palette to the upstream iOS theme.
- OFFGRID's Material color schemes and component palette to Android.
- OFFGRID as the application display name in the iOS project and Android default string resources.
- An original open-corner node mark in primary iOS section navigation and the Android conversation header, replacing the upstream brand glyph while preserving its existing interaction behavior.
- OFFGRID forest/sage launcher artwork for the iOS AppIcon catalog and Android adaptive/density icon resources.

This is the first branding layer, not the completed UI redesign. Navigation, screen composition, app identifiers, extensions, deep links, and original app assets are migrated in subsequent steps.
