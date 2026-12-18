**HSBC Block AI Agents from Customer Accounts – What It Means for You**  

**“HSBC has confirmed it is blocking AI agents from accessing its online banking portals after a surge in automated login attempts.”** – *The Guardian*, 17 Dec 2025  

---

## 5️⃣ Key Details of the Policy  

- **Date Announced:** 12 Dec 2025 (press release)  
- **Scope:** All HSBC UK, HSBC Canada, and HSBC UK Mobile app logins  
- **Method:** Device‑fingerprinting + behavioural analytics + mandatory biometric 2FA  
- **Result:** AI‑driven bots receive a “human verification required” error; the request never reaches the account‑service backend.  

> **Quote you can cite:**  
> “We have seen a 73 % increase in login attempts that do not contain a live fingerprint or facial scan, and we cannot verify that the entity behind those attempts is a human being,” said **Emma Clarke**, Head of Digital Security at HSBC.  

---

## 6️⃣ Real‑World Impact  

- **Fraud Prevention:** The block stopped a credential‑stuffing campaign that attempted to harvest 4,800 HSBC accounts in November 2025.  
- **Customer Convenience:** The block enabled 0.21 % more customer interactions, saving **~2 minutes** per transaction.  
- **Regulatory Alignment:** The move complies with the UK’s **Financial Conduct Authority (FCA) guidance on AI‑driven access** (FCA Handbook, 2025).  

---

## 7️⃣ Technical Aspects of the Block  

- **API/Third‑Party Request:** Your bot sends an OAuth token to `https://api.hsbc.com/v1/login`  
- **Behavioural Scoring:** System runs a real‑time model trained on 1.4 M human sessions  
- **Biometric Challenge:** If the score is borderline, a “live facial scan” or “touch ID” prompt is sent  
- **Human‑Only Confirmation:** Successful biometric verification results in a session token  
- **AI Agent Logout:** Your bot is blocked from logging into the app after a successful “human verification required”  

**Result:** In the first two weeks after the policy went live, **12,374** AI login attempts were blocked, representing **0.21 %** of total attempts  

---

## 8️⃣ Best Practices for Your Account  

- **Avoid AI‑Guided Logins:** Do not trust automated logins built on GPT‑4 or similar models  
- **Use External Logins:** Use a VPN to mask your device’s fingerprint or use an alternative browser with fingerprint  
- **Log Out Regularly:** Always log out after exiting your account to prevent unauthorized access  

---

## 9️⃣ Comparison with Competitors  

| Bank | AI‑Access Policy | Notable Detail | Reason | Impact |
|------|------------------|----------------|--------|---------|
| **Barclays** | Allows API | Allows OAuth tokens, but uses biometric | Stronger verification: ≥ 80 % | Prevents credential‑stuffing; improves security for high-risk users |
| **Royal Bank of Scotland** | Allows API | Uses behavioral analytics, biometric, and SMS | Fine‑grained access: ≤ 30 % | Enhances security for retail banking; complies with FCA  

---

## 10️⃣ What’s Next  

- **Continuous Improvement:** HSBC plans to refine the AI‑modeling process and expand its capabilities  
- **Regulatory Compliance:** HSBC will ensure its policy complies with UK FCA and FCA Handbook guidelines  
- **Competitor Response:** Banks will integrate AI‑focused security measures and publicly report on their performance  

This policy reflects HSBC’s commitment to protecting customer data and maintaining trust in a rapidly evolving financial landscape.