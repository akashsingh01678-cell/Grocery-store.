# eSignet Go Native SSO Integration Specification

## Scope
Define backend behavior for accepting a shared social-media mobile SSO artifact and issuing app-specific tokens.

## Endpoint
`POST /oauth2/native-sso/exchange`

## Request
- `grant_type`: `urn:ietf:params:oauth:grant-type:token-exchange` (or platform-defined native_sso_exchange)
- `subject_token`: shared SSO artifact
- `subject_token_type`: artifact type identifier
- `client_id`: requesting app client id
- `code_verifier`: PKCE verifier (required)
- `device_claims`: device binding metadata
- `attestation`: app/device attestation proof (platform-specific)

## Validation Rules
1. Validate artifact signature, issuer, token type, and expiry.
2. Validate artifact audience/purpose allows SSO exchange.
3. Validate requesting `client_id` is in trusted-app policy.
4. Validate attestation/signature constraints for the app.
5. Validate device binding (if artifact is bound).
6. Enforce one-time or replay-safe semantics via jti/nonce tracking.
7. Enforce PKCE and anti-replay controls.

## Success Response
- `access_token` (app-scoped)
- `id_token` (app audience)
- `refresh_token` (rotating)
- `token_type` = `Bearer`
- `expires_in`
- `scope`
- `session_id` (for centralized logout/revocation)

## Error Codes
- `invalid_request`
- `invalid_client`
- `invalid_grant`
- `invalid_token`
- `unauthorized_client`
- `access_denied`
- `temporarily_unavailable`

## Audit Requirements
Log at minimum:
- timestamp, client_id, subject, session_id
- artifact jti/hash, outcome, failure reason
- attestation verification result
- replay detection flags

## Revocation/Logout
- Revoke by `session_id` should invalidate all app-specific refresh tokens.
- Logout in one app can trigger cross-app logout depending on policy.

## Social Media Ecosystem Policy
- Trusted clients must belong to the same social media publisher allowlist.
- Each app (feed, messaging, creator, short-video, etc.) receives its own audience-bound tokens.
- Token exchange must be denied for clients outside the approved social-media app family.
