# OFFGRID repository instructions

## Product identity
- The product is named **OFFGRID** (uppercase in product-facing branding).
- The creator is **Hatem Dardour**. Credit him in project-level creator/author materials.
- Credit BitChat and permissionless.tech for the original idea/inspiration. Preserve upstream attribution and license notices wherever code is reused.
- Do not leave BitChat names, logos, icons, app labels, screenshots, or UI copy in an OFFGRID release.
- The upstream directories are read-only reference inputs. Do not commit changes to either upstream repository from this project.
- Create original OFFGRID UI and design tokens. Do not ship the upstream visual identity or merely recolor its screens.

## Cross-platform contract
- iOS and Android must use the same documented message, identity, encryption, group, and receipt semantics.
- A feature is not complete until both directions are tested: iOS -> Android and Android -> iOS.
- Keep transport-specific code behind adapters. Bluetooth LE, Wi-Fi Aware, and Nostr must feed the same message model and delivery state machine.
- Do not silently change wire formats. Version changes, migrations, and compatibility fixtures must be reviewed and tested.
- Preserve existing interoperability fixtures and add reciprocal fixtures for OFFGRID changes.

## Security
- Do not invent cryptographic primitives or custom encryption modes. Prefer established, reviewed protocols and libraries already used by the upstream implementations.
- Do not log message plaintext, private keys, recovery phrases, precise location, or authentication material.
- Keep precise location sharing opt-in and visible. Use minimum necessary location precision.
- Treat delivery, read, queued, and transport-handoff states distinctly.
- Emergency wipe must be explicit, tested, and communicate irreversible effects.
- Never claim that OFFGRID has been security-audited unless an independent audit has actually occurred.

## Engineering
- Inspect the target file and relevant callers before editing.
- Prefer small, reviewable changes with tests.
- Keep iOS Swift/SwiftUI and Android Kotlin/Jetpack Compose idiomatic.
- Keep user-visible behavior and terminology aligned across platforms.
- Do not commit signing keys, tokens, passwords, private certificates, or local machine configuration.
- Update docs/PORTING_MATRIX.md when a feature changes state.
- Update docs/ARCHITECTURE.md when a protocol or cross-platform contract changes.
- Run available platform tests/builds before claiming a change compiles. State clearly when a check could not be run.
