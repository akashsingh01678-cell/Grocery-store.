# Native SSO Security Checklist and Test Matrix

## Security Checklist
- [ ] OIDC Authorization Code + PKCE enforced for all mobile clients
- [ ] Trusted-app allowlist defined and version-controlled
- [ ] Shared artifact is not a raw reusable long-lived access token
- [ ] Artifact encrypted at rest in platform secure storage
- [ ] App attestation/signature checks enabled on exchange endpoint
- [ ] Access tokens are app-scoped and short-lived
- [ ] Refresh-token rotation enabled with reuse detection
- [ ] Replay detection for exchange artifact (`jti`/nonce)
- [ ] Central revocation by `session_id` implemented
- [ ] Audit logs for success/failure and anomaly signals implemented
- [ ] Trusted-client policy restricted to same social media app family

## Test Matrix

| Test ID | Scenario | Expected Result |
|---|---|---|
| E2E-01 | Social Feed App interactive login then Social Messaging App silent sign-in | Social Messaging App receives app-specific tokens without credential prompt |
| E2E-02 | Social Messaging App then Creator App silent sign-in chain | Each app receives distinct app-scoped tokens |
| NEG-01 | Expired artifact submitted | `invalid_token`/`invalid_grant` |
| NEG-02 | Artifact with wrong issuer/audience | Rejected with `invalid_token` |
| NEG-03 | Untrusted app client attempts exchange | `unauthorized_client` |
| NEG-09 | App outside social media allowlist attempts exchange | `unauthorized_client` |
| NEG-04 | Tampered artifact signature | Rejected |
| NEG-05 | Missing/invalid PKCE verifier | `invalid_request`/`invalid_grant` |
| NEG-06 | Replay same artifact twice | Second attempt rejected and flagged |
| NEG-07 | Device binding mismatch | Rejected |
| NEG-08 | Attestation failure | `access_denied` |
| REV-01 | Session-level revocation | All linked app refresh tokens invalid |
| REV-02 | Logout from one app with global logout policy | Other apps require re-authentication |
| OBS-01 | Successful exchange logging | Audit record contains required fields |
| OBS-02 | Failed exchange logging | Failure reason and anomaly fields logged |
