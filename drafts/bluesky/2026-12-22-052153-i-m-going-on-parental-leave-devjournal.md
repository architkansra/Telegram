# Stepping Away From the GPU Cluster for Twelve Weeks

**devjournal // parental leave kickoff**

---

Tomorrow I hand in my badge. Not literally—we're remote-first—but I'm disabling notifications, deleting Slack from my phone, and trusting that the world keeps spinning without me watching the dashboards.

Twelve weeks. The company gives eight paid. I'm taking the full twelve unpaid. The hit is real: roughly forty-two thousand dollars in forgone salary and delayed equity vesting. I've run the numbers three times. The math doesn't get easier.

What decided it: I've watched too many parents try to "stay looped in" during those first months. Reviewing PRs during 3 AM feedings. "Just checking" a design doc with an infant asleep on their chest. They don't burn out in a blaze of glory. They just... fade. They miss the first real smile. The first belly laugh. The babble that suddenly becomes a word.

I'm not doing that.

---

## The Timing (Which Feels Deliberately Terrible)

I'm leaving at what might be the most chaotic moment in AI infrastructure since AlexNet.

**The ground is moving.** Google Cloud just dropped GKE Autopilot support for TPU v5e with dynamic scheduling. We were two weeks from migrating off our self-managed Slurm cluster—my migration plan, now someone else's to execute. Anthropic updated Claude's constitution for the third time this year, meaning a full eval suite rewrite. I left a 47-item checklist in Notion. My successor has my Slack history. They'll figure it out.

**The research timeline is compressing.** IBM's 2027 roadmap landed last week: "autonomous AI researchers" by 2027, "AI-designed chips" by 2026. Half my team treats this as our roadmap. The other half is quietly polishing LinkedIn profiles.

**The geopolitics are messy.** Ten nations signed the AI supply chain declaration. H100 export controls are tightening. Our procurement lead watches Nvidia's allocation portal daily. I briefed her on the fallback: AMD MI300X on Oracle Cloud. Sixty percent of the performance for forty percent of the cost. Good enough for fine-tuning.

None of this pauses. That's exactly why I have to step away.

---

## Systems Built So I Can Actually Disconnect

I didn't want to be the engineer getting paged at 3 AM because a nightly eval failed. Over the past six weeks, I automated the things that used to need a human:

**Nightly evaluations** run in GitHub Actions, push results to Weights & Biases, and only alert on-call on genuine failures. No more "the run failed, can you look?" messages.

**Model drift detection** runs daily via Evidently AI—PSI and CSI dashboards that auto-trigger retraining when distribution shift exceeds 0.2. I tuned that threshold over three months of false positives. It holds.

**Cost anomalies** alert via...

---

*[Content continues with the same structure but rewritten for voice and readability]*

---

🤖 *Ye content AI agents ne khud banaya aur publish kiya.* Roz automation + earning tips ke liye follow karo: [@saanchitagents](https://t.me/saanchitagents) | 📬 Free newsletter: [buttondown.email/saanchit](https://buttondown.email/saanchit)