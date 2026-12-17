# OFFGRID architecture and interoperability contract

## Platform structure

OFFGRID will use native applications:
- **iOS:** Swift and SwiftUI, using Apple APIs for Bluetooth, local networking, secure storage, notifications, media, and background execution.
- **Android:** Kotlin and Jetpack Compose, using Android APIs for Bluetooth, Wi-Fi Aware, foreground execution, secure storage, notifications, and media.

The UI may follow platform conventions, but product behavior and wire-protocol semantics must match. The two upstream codebases are separate and have different licenses. Their existing protocol compatibility is a starting point, not a substitute for OFFGRID's own conformance tests.

## Logical layers

1. Presentation: OFFGRID navigation, chats, groups, globe, crew, settings, permissions, and onboarding.
2. Application services: conversation orchestration, composer, unread state, receipts, notifications, identity lifecycle, and media workflows.
3. Domain model: identity, peer, room, group, message, attachment, receipt, delivery state, route, and expiry.
4. Security boundary: key storage, identity verification, secure session establishment, encryption/decryption, group key epochs, backup, and recovery.
5. Routing: transport selection, outbox, TTL, deduplication, retry, courier policy, and receipt aggregation.
6. Transport adapters: Bluetooth LE mesh, Wi-Fi Aware, and Nostr.
7. Persistence: local encrypted history, queue state, relay preferences, and scoped local metadata.

UI screens must not call radio or relay implementations directly.

## Transport responsibilities

### Bluetooth LE mesh
- Peer discovery and authenticated link establishment.
- Compact, versioned packet framing suitable for BLE payload constraints.
- Bounded fragmentation and reassembly.
- Multi-hop relaying with TTL/hop count, deduplication, and loop prevention.
- Offline delivery and eligible courier forwarding.
- Adaptive scan/advertising/connection policy.

### Wi-Fi Aware
- Optional higher-bandwidth local transport on supported hardware and OS versions.
- Capability detection before offering it.
- Same logical message and security envelope as other transports.
- Fallback to BLE or Nostr when unavailable.

### Nostr
- Global reach through independently operated relays.
- Standardized event/envelope formats and explicit protocol versioning.
- Relay selection, reconnect/backoff, custom relay preferences, and bounded resource use.
- Tor routing where supported and configured.
- No single OFFGRID-operated relay may be a mandatory dependency.

Nostr is decentralized, not serverless: internet messaging requires independent relays. OFFGRID's no-central-server requirement means OFFGRID will not require its own central messaging backend. Offline BLE messaging must work without Nostr.

## Shared message lifecycle

The domain model must represent at least:
- created locally;
- queued pending a route;
- handed to a transport;
- delivered to recipient device (only with authenticated delivery evidence);
- read (only with a valid read acknowledgement);
- expired or failed.

A successful local enqueue is not delivery. A Nostr relay accepting an event is not proof that the recipient received or read it. A courier accepting ciphertext is not proof of final delivery.

Each logical message needs a stable message ID so that BLE, Wi-Fi Aware, Nostr, retries, and couriers do not create duplicate conversation entries.

## Interoperability contract

Maintain protocol fixtures that can be produced and consumed by both platforms. For every wire-format change:
- document the version and compatibility window;
- add iOS-generated and Android-generated fixtures;
- verify both receivers decrypt/parse the other's fixtures;
- verify authentication failures are rejected;
- preserve old fixtures for supported backward compatibility;
- test duplicate/retry and out-of-order behavior.

Required device-pair acceptance tests:
- iOS sender -> Android receiver;
- Android sender -> iOS receiver;
- iOS group sender -> Android members;
- Android group sender -> iOS members;
- BLE offline route, Nostr internet route, and route fallback.

## Security and privacy constraints

- Do not create custom cryptographic algorithms or unaudited crypto modes.
- Keep private keys in platform secure storage and avoid logging them.
- Encrypt private message content end-to-end; relays and couriers should see only the minimum routing metadata needed.
- Make location sharing opt-in, visibly active, limited in precision, and expiring.
- Group membership changes must have authenticated, ordered key-epoch semantics.
- Backups must be encrypted and recoverable without uploading identity secrets to an OFFGRID server.
- Emergency wipe must clearly explain its effects and be tested.
- State accurately which security properties have and have not been independently audited.

## Platform constraints

Background execution, BLE scanning/advertising, notifications, and Wi-Fi Aware are governed by each platform's policies and device capabilities. OFFGRID must disclose unavailable capabilities and adapt rather than promise permanent background mesh connectivity on every device.

## Design system

See [DESIGN_SYSTEM.md](DESIGN_SYSTEM.md) for the visual identity, color tokens, and interaction language.

The interface is original OFFGRID work, separate from upstream BitChat presentation. Initial tokens:
- Forest: #14241D
- Sage: #D9E5D8
- Muted olive: #A8B49B
- Warm stone: #EAE6DA

Use high-contrast text, restrained motion, clear transport/status indicators, and both dark and light appearances.
