# Upstream feature and OFFGRID porting matrix

This matrix separates upstream capabilities from OFFGRID implementation status. Presence in an upstream repository does **not** mean that OFFGRID has already ported or validated a feature.

Status definitions:
- **Reference:** identified in an upstream codebase.
- **Planned:** part of approved OFFGRID scope, not yet ported.
- **In progress:** OFFGRID code exists but is incomplete.
- **Implemented:** code is present on both platforms.
- **Verified:** reciprocal tests and required device checks pass on both platforms.

| Feature area | iOS upstream | Android upstream | OFFGRID status | Required OFFGRID proof |
|---|---|---|---|---|
| Public rooms / channels | Yes | Yes | Planned | Matching room IDs and send/receive tests |
| Private direct messages | Yes | Yes | Planned | iOS->Android and Android->iOS crypto fixtures |
| Group messaging | Yes | Audit per protocol release | Planned | Cross-platform member/key-epoch tests |
| History | Yes | Yes | Planned | Persistence and migration tests |
| Delivery/read receipts | Partial / inspect exact semantics | Audit exact semantics | Planned | Status-state and privacy tests |
| Typing indicators | Audit exact support | Audit exact support | Planned | Cross-platform transient event tests |
| IRC commands | Yes | Yes | Planned | Command parity tests |
| Bluetooth LE | Yes | Yes | Planned | Real-device radio tests |
| Multi-hop mesh | Yes | Yes | Planned | TTL, deduplication, loop and hop tests |
| Nostr | Yes | Yes | Planned | Reciprocal Nostr envelope fixtures |
| Automatic routing / queues | Yes | Yes | Planned | Route fallback and restart tests |
| Store-and-forward couriers | Yes | Audit exact support | Planned | Ciphertext-only courier delivery tests |
| Wi-Fi Aware | Check iOS API/device support | Yes | Planned | Capability-gated device tests |
| End-to-end encryption | Yes | Yes | Planned | Security review and cross-platform fixtures |
| Tor | Yes | Yes | Planned | Supported transport leak/fallback tests |
| Password-protected channels | Yes | Yes | Planned | KDF and authenticated access tests |
| Emergency wipe | Yes | Yes | Planned | Key/history/media deletion tests |
| Temporary geographic identities | Yes | Yes | Planned | Expiry and privacy tests |
| Backup and identity recovery | Yes | Partial / audit | Planned | Restore, wrong-passphrase, migration tests |
| Multi-device linking | Yes | Audit exact support | Planned | Pairing and revocation tests |
| Location channels / geohash | Yes | Yes | Planned | Geohash parity and privacy tests |
| Interactive globe | Yes | Yes | Planned | UI and channel-resolution tests |
| Crew Mode / radar / check-ins | Yes | Audit exact support | Planned | Consent, TTL, and offline group tests |
| Invitation links / QR | Yes | Yes | Planned | URI/version and scanner tests |
| Image / file sharing | Yes | Yes | Planned | Cross-platform media transfer tests |
| Voice notes / PTT | Yes | Yes | Planned | Codec and real-device audio tests |
| Encrypted remote media | Yes | Partial / inspect scope | Planned | Encrypt-before-upload and access tests |
| Private group media | Partial / inspect scope | Audit | Planned | Group attachment protocol tests |
| Cashu wallet | Yes | Limited / audit | Planned | Wallet protocol and safety tests |
| Background notifications | Yes | Yes | Planned | Platform-policy and privacy tests |
| Custom Nostr relays | Yes | Yes | Planned | Relay configuration tests |
| Nearby verification | Yes | Yes | Planned | Authentication and QR verification tests |
| Battery optimization | Yes | Yes | Planned | Power and latency measurements |

## First engineering milestone

1. Add pinned read-only upstream references.
2. Build both upstream apps without OFFGRID branding changes to establish a reproducible baseline.
3. Document the shared wire protocols and existing cross-platform fixtures.
4. Create OFFGRID app shells, branding, package identifiers, and original navigation.
5. Port one minimal end-to-end message path and verify both directions.
6. Expand feature-by-feature, updating this matrix only when evidence supports a status change.
