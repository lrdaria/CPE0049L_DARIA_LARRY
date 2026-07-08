# SECURITY REPORT

## Dependency Pinning

This project uses exact package versions listed in `requirements.txt` to ensure consistent builds and reduce supply-chain risks.

Installed third-party packages:

- PyJWT
- bcrypt
- requests

---

## Mock Vulnerability Assessment

### Vulnerability 1 – Hardcoded JWT Secret

**Risk:** High

**Description:**
The JWT secret key is currently stored in source code.

**Recommendation:**
Move the secret key to an environment variable.

---

### Vulnerability 2 – Hardcoded Credentials

**Risk:** Medium

**Description:**
Authentication credentials should not be stored directly in source code.

**Recommendation:**
Use a secure secrets manager or environment variables.

---

### Vulnerability 3 – Missing HTTPS Enforcement

**Risk:** Medium

**Description:**
JWT tokens should only be transmitted over encrypted HTTPS connections.

**Recommendation:**
Enable HTTPS in production environments.

---

### Vulnerability 4 – Missing Rate Limiting

**Risk:** Medium

**Description:**
Authentication endpoints are susceptible to brute-force attacks.

**Recommendation:**
Implement request rate limiting and account lockout policies.

---

## Security Recommendations

- Store secrets in environment variables.
- Use HTTPS for all API traffic.
- Hash passwords with bcrypt.
- Rotate JWT secret keys regularly.
- Keep dependencies updated.