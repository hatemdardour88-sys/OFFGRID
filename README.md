# OFFGRID

**Communication without boundaries.**

**Created by Hatem Dardour.**

OFFGRID is a privacy-focused, cross-platform messaging project for iOS and Android. It is designed to keep conversations working across platform boundaries and, where device capabilities allow, without an internet connection.

The product direction combines local Bluetooth LE mesh, optional Wi-Fi Aware links, and decentralized Nostr relays for internet reach. OFFGRID will not require a phone number or a centrally operated messaging account.

> **Project status: bootstrap / port assessment.** The feature list below is the target specification, not a claim that every feature is already implemented in OFFGRID. Existing upstream implementations are being audited, adapted, tested, and rebranded before any release.

## Origin and acknowledgements

OFFGRID is an independent project created by **Hatem Dardour**. The original product idea and inspiration are credited to **BitChat**, created by the permissionless.tech team. OFFGRID acknowledges BitChat for demonstrating the concept of privacy-focused, decentralized messaging that can work over nearby Bluetooth mesh networks as well as internet-based Nostr relays.

- [BitChat iOS/macOS source](https://github.com/permissionlesstech/bitchat)
- [BitChat Android source](https://github.com/permissionlesstech/bitchat-android)

We are grateful to the BitChat creators and contributors for making their work available. OFFGRID has its own name, identity, interface, product direction, and implementation roadmap. Where upstream source code is reused or adapted, the corresponding upstream license and notices will be preserved. This acknowledgement credits the inspiration; it does not imply endorsement by or affiliation with the BitChat team.

## Working with the pinned upstream references

The original BitChat projects are included as read-only Git submodules for source inspection and porting. Clone OFFGRID with both references checked out:

```bash
git clone --recurse-submodules https://github.com/hatemdardour88-sys/OFFGRID.git
cd OFFGRID
```

Or initialize them after cloning:

```bash
git submodule update --init --recursive
```

- `upstream/ios` — pinned BitChat iOS/macOS source
- `upstream/android` — pinned BitChat Android source

These are reference snapshots, not yet OFFGRID-branded application targets. Ported OFFGRID application code will live outside the submodule directories.

### Apply the OFFGRID branding overlay

After cloning with submodules, apply the OFFGRID-owned name and visual theme to the local source checkouts:

```bash
python3 scripts/apply-offgrid-branding.py
```

This applies OFFGRID's forest/sage palettes, app display name, original navigation mark, and launcher icons to both source trees. It changes only your local submodule working trees; it does not write to either upstream BitChat repository. The CI workflows apply the same overlay before testing/building.

The current CI baseline still uses upstream project identifiers internally while the app display name and visual theme are being adapted. OFFGRID-specific bundle/application IDs, deep links, and extension identifiers are a separate migration step and are not yet release-ready.

## Product principles

- **Cross-platform first:** an iPhone and an Android phone must be able to exchange messages in both directions.
- **Offline-capable:** local messaging and supported mesh relays must not require internet access.
- **Decentralized internet transport:** Nostr relays provide global reach without an OFFGRID-operated central messaging server.
- **Privacy by default:** cryptographic identities instead of mandatory phone numbers, encrypted private conversations, explicit location sharing, and local control of identity data.
- **Honest delivery state:** queued, sent, delivered, and read are distinct states and must never be conflated.
- **Original identity:** OFFGRID has its own visual design, name, iconography, copy, and interaction design. It will not ship with BitChat branding or a lightly recolored BitChat interface.

## Platforms and technology

| Platform | UI and language | Upstream reference |
|---|---|---|
| iOS | Swift / SwiftUI | [permissionlesstech/bitchat](https://github.com/permissionlesstech/bitchat) |
| Android | Kotlin / Jetpack Compose | [permissionlesstech/bitchat-android](https://github.com/permissionlesstech/bitchat-android) |

The two upstream applications are separate repositories. Their protocol compatibility is a useful starting point, but OFFGRID will maintain and test its own cross-platform compatibility contract.

## Target feature set

All features below are in the approved OFFGRID product scope. Implementation status will be tracked separately in the porting matrix.

### Messaging
- Public chat rooms, private direct messages, and group messaging
- Local message history
- Delivery receipts, read receipts, and typing indicators
- IRC-style commands

### Connectivity and routing
- Bluetooth LE messaging and multi-hop mesh networking
- Store-and-forward couriers
- Internet messaging over Nostr
- Automatic transport selection and offline message queues
- Wi-Fi Aware where the operating system and device support it
- Custom Nostr relay configuration

### Privacy and identity
- End-to-end encryption
- No mandatory accounts, email addresses, or phone numbers
- No centrally operated OFFGRID messaging server
- Tor routing for supported internet transports
- Password-protected channels
- Emergency local data wipe
- Temporary geographic identities
- Encrypted backups, identity recovery, and multi-device linking
- Nearby identity verification

### Location and groups
- Opt-in location-based channels and geographic chat rooms
- Interactive globe
- Offline Crew Mode, Crew Radar, and group check-ins
- Friend invitation links and QR codes

### Media and utilities
- Image and file sharing
- Voice notes and push-to-talk audio
- Encrypted remote media and private group media
- Optional Cashu wallet
- Opt-in background notifications
- Battery-aware transport behavior

## Architecture direction

OFFGRID uses native platform applications with a shared, versioned interoperability contract:

1. **Identity and cryptography:** define key formats, peer identifiers, session setup, authenticated message envelopes, and recovery semantics.
2. **Message model:** define stable message IDs, conversation/group IDs, timestamps, attachments, status transitions, and expiry rules.
3. **Transport adapters:** Bluetooth LE, Wi-Fi Aware, and Nostr implement the same routing and delivery interface.
4. **Routing and queues:** choose a viable transport, prevent duplicate delivery, enforce hop limits and expiry, and retry queued messages safely.
5. **Persistence:** keep local history and private keys protected using platform security facilities.
6. **User interface:** implement the OFFGRID design system independently on each platform while preserving the same behavior and terminology.

Nostr is decentralized, not serverless: internet delivery requires independently operated relays. OFFGRID will not depend on one OFFGRID-owned relay for normal operation. Local Bluetooth mesh remains the offline transport.

## Brand direction

The OFFGRID interface uses a restrained field-technology aesthetic: deep forest tones, muted sage and olive accents, warm neutral surfaces, clear status indicators, and restrained motion. The interface must remain legible and accessible in both dark and light appearances.

Initial palette:
- Forest: `#14241D`
- Sage: `#D9E5D8`
- Muted olive: `#A8B49B`
- Warm stone: `#EAE6DA`

These are design tokens, not a restriction on accessibility contrast adjustments.

## Upstream references and licensing

OFFGRID is using the following public projects as technical references and potential source-code foundations:

- [BitChat iOS/macOS](https://github.com/permissionlesstech/bitchat) — upstream repository declares the Unlicense.
- [BitChat Android](https://github.com/permissionlesstech/bitchat-android) — upstream repository declares the MIT License.

The iOS and Android repositories have different licenses. Their notices must be preserved for reused portions, and third-party dependency licenses must be audited before distribution. OFFGRID-specific code and assets will be clearly distinguished from upstream-derived code. See [docs/UPSTREAM_AND_LICENSING.md](docs/UPSTREAM_AND_LICENSING.md).

## Creator and project credit

- **Creator:** Hatem Dardour
- **Idea and inspiration:** BitChat by permissionless.tech
- **Upstream technical references:** BitChat iOS/macOS and BitChat Android

See [CREDITS.md](CREDITS.md) and [docs/UPSTREAM_AND_LICENSING.md](docs/UPSTREAM_AND_LICENSING.md) for detailed acknowledgements and licensing notes.

## Development status

See:
- [Product specification](docs/PRODUCT_SPEC.md)
- [Architecture and interoperability contract](docs/ARCHITECTURE.md)
- [Upstream feature and porting matrix](docs/PORTING_MATRIX.md)
- [Upstream and licensing notes](docs/UPSTREAM_AND_LICENSING.md)

No build, device interoperability test, or security audit is implied by the presence of a feature in the target scope. Each release must pass iOS/Android protocol tests and real-device Bluetooth tests.
