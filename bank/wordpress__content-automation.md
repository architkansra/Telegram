# Content automation

# How I Automate Content Production for My Niche Sites  

I run a handful of micro‑sites that each need 20‑30 fresh articles a month. Writing every piece by hand used to eat 40‑50 hours of my week. After a few months of trial and error I built a repeatable pipeline that cuts the hands‑on time to roughly 8‑10 hours while still delivering search‑ready copy. Below is the exact system I use, the tools that make it work, and the one trade‑off I still live with.

---

## 1. Capture ideas in a single source of truth  

**Tool:** Airtable (free tier)  
**Structure:**  
| Field | Type | Example |
|-------|------|---------|
| Title | Single line text | “Best budget espresso machines under $200” |
| Keyword | Single line text | “budget espresso machine” |
| Search volume | Number | 1,200 |
| Competition | Single select (Low/Med/High) | Low |
| Status | Single select (Idea → Outline → Draft → Review → Published) | Idea |
| Assigned to | Collaborator | Me / VA |

Every time I spot a keyword (via Ahrefs, Ubersuggest, or a competitor gap analysis) I add a row. The board view lets me drag cards through the workflow without opening a separate project manager.

---

## 2. Generate outlines automatically  

**Tool:** Zapier + OpenAI API (GPT‑4)  

1. **Trigger:** New record in Airtable with Status = “Idea”.  
2. **Action:** Send a prompt to GPT‑4:  

   ```
   You are an SEO content strategist. Create a detailed outline for a 1,500‑word article targeting the keyword “{{Keyword}}”. Include H2/H3 headings, bullet points for each section, and a list of 5‑7 LSI terms to weave in.
   ```

3. **Result:** Zapier writes the outline back into the “Outline” long‑text field and moves Status to “Outline”.

The prompt is saved as a Zapier “Code” step so I can tweak it once and have it apply to every new idea. On average the API returns a usable outline in 12‑15 seconds.

---

## 3. Produce a first draft  

**Tool:** Custom Python script (run on a $5/mo DigitalOcean droplet)  

The script pulls every record where Status = “Outline”, feeds the outline plus the keyword into the same GPT‑4 endpoint with a second prompt:

```
Write a 1,500‑word article following this outline. Use a conversational, practitioner tone. Insert the LSI terms naturally. Keep paragraphs under 4 sentences. Add a table of contents at the top.
```

The script writes the raw markdown into the “Draft” field and flips Status to “Draft”.  
**Performance:** ~30 seconds per article, 30 articles ≈ 15 minutes of compute time.

---

## 4. Human‑in‑the‑loop edit  

I (or a part‑time editor) open the Airtable record, copy the markdown into VS Code, and run a quick checklist:

- **Fact check** any stats or product specs (≈ 2 minutes).  
- **Tone pass** – replace any overly “AI‑sounding” transitions with my own voice (≈ 3 minutes).  
- **SEO pass** – verify keyword density (target 1‑1.5 %), add internal links to existing posts (≈ 2 minutes).  

Total edit time per piece: **7‑9 minutes**. After the pass I change Status to “Review”.

---

## 5. Push to WordPress automatically  

**Tool:** WordPress REST API + Zapier  

1. **Trigger:** Status = “Review”.  
2. **Action:** POST to `/wp/v2/posts` with:  

   - `title` ← Airtable Title  
   - `content` ← Markdown converted to HTML via a small `markdown-it` step in Zapier  
   - `status` = “draft” (so I can do a final preview)  
   - `categories` / `tags` pulled from a lookup table in Airtable  

3. **Follow‑up:** Zapier adds the returned post ID back to Airtable and sets Status = “Published” once I hit “Publish” in the WP admin.

The whole publish step takes < 5 seconds per article.

---

## 6. Numbers that matter  

| Metric | Before automation | After automation |
|--------|-------------------|------------------|
| Articles / month | 12‑15 (hand‑written) | 30‑35 |
| Hands‑on hours / month | 45‑55 | 8‑10 |
| Average cost per article (tools + VA) | $0 (my time) | $1.20 (API + VA) |
| Organic traffic growth (6‑month window) | +12 % | +38 % |

The traffic lift comes from sheer volume plus the ability to target long‑tail keywords I previously ignored.

---

## 7. The honest limitation  

**Quality control still needs a human eye.**  
Even with a tight prompt, GPT‑4 occasionally hallucinates a spec (e.g., “15‑bar pressure pump” on a machine that only has 9 bars) or produces a paragraph that feels like a textbook definition rather than a practitioner’s tip. If I skip the 7‑minute edit, the error rate climbs to ~4 % of published posts, which shows up as higher bounce rates and occasional manual penalties. The trade‑off is clear: **speed vs. absolute factual accuracy**. I accept the extra edit time because it protects the site’s authority.

---

## 8. Quick start checklist (copy‑paste into your own
