# OFFGRID product specification

**Product:** OFFGRID  
**Creator:** Hatem Dardour  
**Inspiration:** BitChat by permissionless.tech  
**Tagline:** Communication without boundaries.  
**Platforms:** iOS and Android

## Product promise

OFFGRID is a privacy-focused, cross-platform messaging application. People using iOS and Android must be able to exchange messages in both directions, over internet relays or supported nearby radio transports. It does not require a phone number or a centrally operated OFFGRID messaging account. Offline communication is a first-class capability.

The feature list below is the approved target scope. It is not a statement that every feature has already been implemented in OFFGRID.

## 1. Messaging
1. Public chat rooms.
2. Private direct messages.
3. Group messaging.
4. Persistent local message history.
5. Delivery receipts with explicit queued, sent, transport-handoff, and delivered states.
6. Read receipts, respecting user privacy settings.
7. Short-lived typing indicators.
8. IRC-style slash commands.

## 2. Connectivity and routing
9. Bluetooth Low Energy messaging.
10. Decentralized local mesh networking.
11. Bounded multi-hop communication with TTL and deduplication.
12. Internet messaging through Nostr.
13. Automatic transport selection based on availability, reachability, user policy, and privacy.
14. Durable offline message queues with expiry and retry.
15. Store-and-forward couriers carrying encrypted payloads.
16. Wi-Fi Aware on supported devices and OS versions.

## 3. Privacy and security
17. End-to-end encryption for private conversations.
18. No mandatory accounts, email addresses, or phone numbers.
19. No centrally operated OFFGRID messaging server.
20. Tor routing for supported internet transports.
21. Password-protected channels using established password derivation and authenticated encryption.
22. Emergency local data wipe.
23. Temporary, scoped geographic identities.
24. Encrypted backups and identity recovery.
25. Secure multi-device linking.
26. Nearby device identity verification.
27. Custom Nostr relay configuration.

## 4. Location and community
28. Location-based channels.
29. Geographic chat rooms at multiple precision levels.
30. Interactive globe.
31. Offline Crew Mode.
32. Crew Radar with explicit, temporary location sharing.
33. Group check-ins (Safe, Moving, Meetup, SOS) with consent and expiry.
34. Friend invitation links and QR codes.

## 5. Media and additional communication
35. Image sharing.
36. File sharing with integrity checks and safe size limits.
37. Voice notes.
38. Push-to-talk audio.
39. Encrypted remote media.
40. Private group media with correct group membership/key-epoch semantics.
41. Optional Cashu wallet, isolated from core messaging.
42. Opt-in background notifications with privacy-conscious payloads.
43. Battery-aware transport and scan scheduling.

## Non-negotiable acceptance requirements

### Cross-platform interoperability
- iPhone -> Android direct message.
- Android -> iPhone direct message.
- iPhone <-> Android group messaging.
- Same public-room identifiers and semantics on both platforms.
- Interoperable encrypted message envelopes.
- Matched receipt, attachment, expiry, and membership-event semantics.
- Unsupported transports must fall back without duplicating or changing message identity.

### Offline behavior
- Nearby supported devices exchange messages with internet disabled.
- Mesh routing enforces hop/TTL limits and duplicate suppression.
- Queued messages survive app restarts within retention policy and expire correctly.
- The UI distinguishes queued, sent, delivered, and read.

### Privacy behavior
- No mandatory phone, email, or central account.
- Location sharing is explicitly activated and visible.
- Precise location is not exposed by default.
- Plaintext and key material never enter logs or analytics.
- Emergency wipe and identity recovery are tested on both platforms.

### Release quality
- Track feature parity instead of assuming it.
- Explain unsupported device/OS capabilities in the UI.
- Do not make security-audit or anonymity claims without appropriate verification.
- Test radio behavior on real devices; emulator-only tests cannot validate BLE mesh behavior.
