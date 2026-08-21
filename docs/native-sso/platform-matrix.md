# Native SSO Platform Matrix for Social Media Apps (Mobile)

| Area | iOS | Android |
|---|---|---|
| Secure shared storage | Keychain Access Groups (same Team ID) | Token broker app/service or encrypted storage guarded by signature-level trust |
| App trust anchor | Apple Team ID + bundle ID allowlist | Signing certificate digest + package name allowlist |
| At-rest protection | Keychain + Secure Enclave-backed keys where available | Android Keystore (StrongBox/hardware-backed where available) |
| Recommended shared artifact | Session-continuation artifact or refresh-capable SSO artifact | Session-continuation artifact or refresh-capable SSO artifact |
| Not recommended | Sharing raw long-lived access tokens | Plain SharedPreferences, world-readable content providers |
| Backend proof inputs | client_id, artifact, device binding, app attestation evidence | client_id, artifact, signing proof/attestation, device binding |
| Failure handling | Fallback to interactive OIDC login | Fallback to interactive OIDC login |

## Constraints
- Works only for explicitly trusted first-party social media apps in the same publisher ecosystem.
- Artifact scope must be limited to SSO continuation/exchange purpose.
- Access tokens must remain app-specific and short-lived.

## Social Media App Notes
- Use this pattern for app families such as a social feed app, messaging app, and creator app from the same company.
- Do not apply this trust policy to unrelated third-party apps.
