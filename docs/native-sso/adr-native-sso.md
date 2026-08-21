# ADR: Native SSO for Mobile Apps with eSignet Go

## Status
Proposed

## Context
We need Native SSO across first-party mobile apps so a user who signs in once can silently authenticate in another app on the same device.

## Decision
1. Use OIDC Authorization Code + PKCE for each mobile app client.
2. Use shared IdP session continuation/token-exchange, not direct access-token reuse across apps.
3. Share only a secure SSO session artifact (or refresh-capable artifact) between trusted first-party apps.
4. Mint app-specific access/ID tokens for each app after backend validation.

## Trust Model
- First-party apps are pre-registered and explicitly trusted.
- App trust is enforced via client metadata and platform attestation/signature checks.
- Session artifact is device-bound and encrypted at rest.

## Consequences
- Better isolation between apps because each app gets app-scoped tokens.
- Additional backend complexity (token exchange endpoint, trust policy, replay detection).
- Requires platform-specific secure storage implementation.

## Threat Model (summary)
- Token theft from local storage
- Replay of shared session artifacts
- Rogue app pretending to be trusted
- Cross-app token substitution
- Session fixation and long-lived compromised refresh credentials

## Mitigations
- Hardware-backed key storage, encryption-at-rest
- PKCE mandatory, short access-token TTL, refresh-token rotation
- One-time/non-replayable exchange artifacts with jti tracking
- Device-bound claims and app attestation/signature verification
- Central revocation and cross-app logout propagation
