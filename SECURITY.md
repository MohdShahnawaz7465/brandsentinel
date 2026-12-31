# Security Policy

## Reporting a Vulnerability
Please report security issues privately via GitHub Security Advisories or email rather than opening a public issue.

## Security Design Highlights
- **Client-side redaction + server-side defense in depth:** Emails, phone numbers, and confidential names are redacted before prompts leave the backend.
- **Passwords & tokens:** User passwords use per-user salted `PBKDF2-HMAC-SHA256` with `hmac.compare_digest` verification; signed session tokens require a non-placeholder `AUTH_SECRET` (>= 16 chars).
- **Workspace isolation & RBAC:** Writers cannot approve their own drafts, and Legal escalation is enforced server-side from built-in sources.
- **HTTP hardening:** Security response headers (`X-Content-Type-Options`, `X-Frame-Options`, `Referrer-Policy`, `Permissions-Policy`), rate limiting on AI/login/signup routes, and input size caps on Pydantic models.
- **Deployment note:** Always set explicit `ALLOWED_ORIGINS` in production instead of `*`.
