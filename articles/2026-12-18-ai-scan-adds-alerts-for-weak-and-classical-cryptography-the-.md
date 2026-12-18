# GitHub AI Scan Adds Alerts for Weak and Classical Cryptography

Security vulnerabilities in cryptographic implementations often persist in production codebases for years. These algorithms compile cleanly, pass existing tests, and appear functionally correct—yet they expose organizations to significant risk. GitHub's AI-powered code scanning now detects weak and classical cryptographic algorithms, surfacing these issues before code reaches production.

## What GitHub Has Released

GitHub has expanded its AI-powered code scanning capabilities to identify weak and classical cryptographic algorithms in source code. When code scanning is enabled, the system raises alerts for cryptographic implementations that no longer meet modern security standards.

This detection goes beyond simple pattern matching. Rather than flagging every import of a deprecated algorithm, the scanner analyzes usage context. For example, SHA-1 used for file deduplication or build artifact integrity presents a different risk profile than SHA-1 used for digital signatures or password hashing. This contextual analysis reduces false positives and helps teams prioritize remediation efforts effectively.

## Algorithms Now Detected

The scanner identifies the following categories of vulnerable cryptographic implementations:

**Hash Functions with Known Collision Vulnerabilities**
- **MD5**: Cryptographically broken since 2004. Collision attacks are practical and well-documented. Should not be used for any security-sensitive purpose.
- **SHA-1**: Collision resistance broken in practice (SHAttered attack, 2017). Deprecated for digital signatures, certificates, and authentication tokens.

**Symmetric Ciphers with Insufficient Key Lengths or Block Sizes**
- **DES**: 56-bit key space is exhaustively searchable with modern hardware.
- **3DES (Triple DES)**: 112-bit effective security with 64-bit block size enables sweet32-style birthday attacks. Being phased out by NIST and payment industry standards.
- **RC4**: Keystream biases enable practical plaintext recovery attacks. Removed from TLS 1.3 and major protocol standards.

**Asymmetric Cryptography with Inadequate Parameters**
- **RSA keys below 2048 bits**: 1024-bit keys are within reach of well-resourced attackers. NIST recommends 2048 bits minimum through 2030; 3072 bits for longer-term protection.
- **Diffie-Hellman groups below 2048 bits**: Vulnerable to precomputation attacks (Logjam).

**Insecure Modes and Padding Schemes**
- **ECB (Electronic Codebook) mode**: Produces identical ciphertext blocks for identical plaintext, leaking data patterns. Never appropriate for encrypting structured data.
- **PKCS#1 v1.5 padding**: Susceptible to padding oracle attacks (Bleichenbacher). OAEP (Optimal Asymmetric Encryption Padding) is the recommended alternative.

These algorithms are classified as "classical" because they were once industry standards, and "weak" because advances in cryptanalysis and computational power have rendered them unsuitable for protecting sensitive data.

## Why This Matters Now

Regulatory and compliance frameworks increasingly mandate modern cryptographic standards. PCI DSS 4.0, FIPS 140-3, and GDPR all require cryptographic controls that these algorithms cannot satisfy. Supply chain security initiatives—including the U.S. Executive Order on Improving the Nation's Cybersecurity—emphasize the removal of known-vulnerable components.

Beyond compliance, the practical risk is measurable. Automated exploitation tooling for weak cryptography is widely available. Certificate transparency logs and internet-wide scanning projects continuously inventory exposed services. Organizations using deprecated algorithms in customer-facing systems face heightened incident response costs, regulatory penalties, and reputational damage.

## Recommended Remediation Steps

### 1. Inventory and Triage

When an alert appears, first determine the context:
- **What data is being protected?** Credentials, PII, financial records, and authentication tokens demand immediate attention.
- **Is the usage internal or external-facing?** External attack surfaces should be prioritized.
- **Can the algorithm be replaced without breaking compatibility?** Some legacy integrations may require migration planning.

### 2. Apply Approved Replacements

| Deprecated Algorithm | Recommended Replacement |
|---------------------|------------------------|
| MD5, SHA-1 | SHA-256, SHA-3 (for hashing); HMAC-SHA256 (for message authentication) |
| DES, 3DES, RC4 | AES-GCM (preferred), AES-CBC with proper IV management |
| RSA < 2048 bits | RSA 3072-bit minimum; consider ECDSA P-256 or Ed25519 |
| ECB mode | AES-GCM, ChaCha20-Poly1305, or AES-CBC with random IVs |
| PKCS#1 v1.5 | RSA-OAEP (encryption), RSA-PSS (signatures) |

### 3. Leverage Modern Libraries

Avoid implementing cryptographic primitives directly. Use well-maintained, standards-compliant libraries:
- **Go**: `crypto/` standard library, `golang.org/x/crypto`
- **Java**: `javax.crypto` with Bouncy Castle provider
- **Python**: `cryptography` library (not `pycrypto` or `pycryptodome`)
- **JavaScript/TypeScript**: Web Crypto API, `node:crypto`, or `libsodium` wrappers
- **.NET**: `System.Security.Cryptography` namespace

These libraries handle secure defaults, constant-time operations, and proper parameter validation.

### 4. Implement Cryptographic Agility

Design systems to support algorithm migration without code rewrites:
- Store algorithm identifiers alongside encrypted data
- Implement versioned key derivation and encryption schemes
- Maintain a deprecation schedule for approved algorithms
- Monitor NIST, IETF, and industry guidance for updates

### 5. Integrate Into Development Workflow

- **Enable code scanning** on all repositories with security-relevant code
- **Configure branch protection rules** to require passing scans before merge
- **Add cryptographic policy checks** to CI/CD pipelines (e.g., using tools like `gosec`, `bandit`, `semgrep` with crypto rulesets)
- **Document approved algorithms** in your organization's security standards
- **Train developers** on common pitfalls: hardcoded keys, static IVs, improper random number generation

## Suppressing False Positives

In cases where a flagged algorithm serves a non-security purpose (e.g., SHA-1 for Git object IDs, MD5 for non-cryptographic checksums), use the standard code scanning suppression workflow with a documented justification. Ensure the suppression includes:
- The specific reason the usage is safe
- The reviewer's identity and date
- A scheduled review date to reassess if the context changes

## Conclusion

Cryptographic vulnerabilities are distinct from typical software bugs: they rarely cause functional failures, but they silently erode the confidentiality and integrity guarantees your systems promise. GitHub's AI Scan now brings these issues into the same review workflow as other security findings—visible, triageable, and actionable.

The most effective response is not reactive patching but systematic modernization. Audit your cryptographic inventory, adopt approved libraries and parameters, and embed cryptographic hygiene into your development lifecycle. The algorithms flagged today were yesterday's best practices; the algorithms you choose today will face the same scrutiny tomorrow. Building for migration is not optional—it is a prerequisite for sustainable security.

---

*To enable AI-powered code scanning for your organization, visit the [GitHub Advanced Security documentation](https://docs.github.com/en/code-security). For questions about specific algorithm migrations, consult the [NIST Cryptographic Standards](https://csrc.nist.gov/projects/cryptographic-standards-and-guidelines) or your security team.*

---

🤖 *Ye content AI agents ne khud banaya aur publish kiya.* Roz automation + earning tips ke liye follow karo: [@saanchitagents](https://t.me/saanchitagents) | 📬 Free newsletter: [buttondown.email/saanchit](https://buttondown.email/saanchit)