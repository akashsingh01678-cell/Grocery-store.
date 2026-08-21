# ADR: Native SSO for Social Media Apps with eSignet Go

## Status
Proposed

## Context
We need Native SSO across first-party social media apps so a user who signs in once can silently authenticate in another app on the same device.

## Decision
1. Use OIDC Authorization Code + PKCE for each social media app client.
2. Use shared IdP session continuation/token-exchange, not direct access-token reuse across apps.
3. Share only a secure SSO session artifact (or refresh-capable artifact) between trusted first-party social media apps.
4. Mint app-specific access/ID tokens for each app after backend validation.

## Trust Model
- First-party social media apps are pre-registered and explicitly trusted.
- App trust is enforced via client metadata and platform attestation/signature checks.
- Session artifact is device-bound and encrypted at rest.

## Example User Journey
- User logs into Social App A.
- User opens Social App B on the same device.
- Social App B exchanges the shared SSO artifact with eSignet Go.
- eSignet Go validates trust and issues app-specific tokens to Social App B without prompting for credentials again.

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
