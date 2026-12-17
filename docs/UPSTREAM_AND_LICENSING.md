# Upstream projects, acknowledgement, and licensing

## Creator and inspiration

OFFGRID was created by **Hatem Dardour**.

The original idea and product inspiration are credited to **BitChat**, created by the **permissionless.tech** team. OFFGRID acknowledges BitChat for demonstrating privacy-focused decentralized messaging over nearby Bluetooth mesh and internet-based Nostr transports.

Upstream repositories:
- https://github.com/permissionlesstech/bitchat
- https://github.com/permissionlesstech/bitchat-android

OFFGRID is an independent project. This credit does not imply endorsement, sponsorship, maintenance, or affiliation by BitChat or permissionless.tech.

## Upstream source licenses observed

At the time these references were pinned:
- The iOS/macOS repository's root LICENSE declares the Unlicense/public-domain dedication.
- The Android repository's root LICENSE.md declares the MIT License.

The licenses are not interchangeable. Keep the relevant license and notices with each reused source portion. The MIT notice and permission text must be retained for Android-derived MIT-licensed code. Preserve any notices present in reused source files and review all dependency licenses.

## Pinned references

The Git submodules point to these upstream repositories:
- iOS/macOS: https://github.com/permissionlesstech/bitchat
- Android: https://github.com/permissionlesstech/bitchat-android

The exact commit IDs are recorded by the gitlinks in the OFFGRID repository. Update them deliberately after reviewing upstream changes.

## Reuse policy

- Treat upstream submodules as read-only reference snapshots.
- Port or adapt code into OFFGRID-owned source paths in reviewable changes.
- Keep a provenance note for substantial adapted modules.
- Do not copy upstream logos, app icons, screenshots, or product UI as OFFGRID assets.
- Rebuild the interface around OFFGRID's independent design system.
- Audit third-party dependencies, generated code, fonts, icons, geographic datasets, and media assets individually.
- Do not claim that all repository contents are automatically covered by a single root license.

Before public distribution, review all inherited notices and dependencies and choose an explicit license for original OFFGRID code. Obtain legal review for any uncertain provenance or licensing question.
