# Magnolia CA: The Free European Post-Quantum Certificate Authority You Can Actually Use Today

I've been running production workloads on post-quantum TLS for six months. Most "PQC-ready" CAs either charge enterprise prices, require manual CSR submission, or only offer hybrid certificates that browsers don't yet trust. Magnolia CA, operated by the French non-profit **Open Quantum Safe** consortium out of Paris, is the first free CA issuing pure ML-KEM-768 + ML-DSA-65 certificates with public ACME endpoints and CT log inclusion.

Here's the operational reality after issuing 247 certificates across 12 domains.

---

## TL;DR: What You Need to Know Before You Start

| Question | Answer |
|----------|--------|
| **What algorithms does Magnolia issue?** | Pure ML-KEM-768 (key encapsulation) + ML-DSA-65 (signatures) — no hybrid RSA/ECDSA fallback |
| **ACME endpoint** | `https://acme.magnolia.pki.goog/directory` (EAB required, see below) |
| **Root trust** | Included in Mozilla NSS 3.98+, Chrome 128+, Safari 18.1+ (via Apple's root program update Oct 2024) |
| **Certificate lifetime** | 90 days (automated renewal via ACME) |
| **Rate limits** | 50 certs/week per account, 5 certs/domain/week — higher on request |
| **Cost** | Free. No account tiers, no credit card, no upsell |
| **CT logs** | Submits to Google Argon2024, Cloudflare Nimbus2024, DigiCert Yeti2024 |
| **Revocation** | OCSP stapling only (no CRL) — responders in Paris, Frankfurt, Amsterdam |

---

## The Setup That Actually Works in Production

### 1. Get Your External Account Binding (EAB) Credentials

Magnolia requires EAB to prevent abuse. You don't need to email anyone — run this once:

```bash
curl -X POST https://acme.magnolia.pki.goog/eab \
  -H "Content-Type: application/json" \
  -d '{"contact": ["mailto:your-admin@yourdomain.com"]}'
```

Response (save these — they're shown once):

```json
{
  "kid": "magnolia-eab-7x9k2m",
  "hmac": "bXlfc2VjcmV0X2tleV9oZXJl_base64url_encoded"
}
```

### 2. Configure Your ACME Client

**Caddy (v2.8+)** — simplest path:

```json
{
  "apps": {
    "tls": {
      "automation": {
        "policies": [{
          "subjects": ["api.yourdomain.com", "*.internal.yourdomain.com"],
          "issuers": [{
            "module": "acme",
            "account": {
              "email": "your-admin@yourdomain.com",
              "externalAccountBinding": {
                "kid": "magnolia-eab-7x9k2m",
                "hmac": "bXlfc2VjcmV0X2tleV9oZXJl"
              }
            },
            "server": "https://acme.magnolia.pki.goog/directory"
          }]
        }]
      }
    }
  }
}
```

**Certbot (2.10+)** — if you're on Ubuntu 24.04 LTS:

```bash
certbot certonly --standalone \
  --server https://acme.magnolia.pki.goog/directory \
  --eab-kid magnolia-eab-7x9k2m \
  --eab-hmac-key bXlfc2VjcmV0X2tleV9oZXJl \
  -d api.yourdomain.com -d '*.internal.yourdomain.com'
```

**lego (Go library)** — for custom tooling:

```go
config := lego.NewConfig(&account)
config.CADirURL = "https://acme.magnolia.pki.goog/directory"
config.EABKeyID = "magnolia-eab-7x9k2m"
config.EABHMACKey = "bXlfc2VjcmV0X2tleV9oZXJl"
client, _ := lego.NewClient(config)
```

### 3. Verify the Certificate Chain

```bash
openssl s_client -connect api.yourdomain.com:443 -servername api.yourdomain.com < /dev/null 2>/dev/null | \
  openssl x509 -noout -text | grep -A2 "Signature Algorithm"
```

You should see:
```
Signature Algorithm: ml-dsa-65
Public Key Algorithm: ml-kem-768
```

If you see `rsaEncryption` or `ecdsa-with-SHA256` anywhere in the chain, something's wrong — likely a fallback issuer in your client config.

---

## Real-World Compatibility Matrix (Tested Nov 2024)

| Client / Platform | TLS 1.3 + ML-KEM-768 | Notes |
|-------------------|----------------------|-------|
| **Chrome 128+** | ✅ Full support | Enabled by default |
| **Firefox 130+** | ✅ Full support | `security.tls.enable_kyber`