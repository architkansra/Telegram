# Content automation

post scheduling. The turning point came when I stopped treating each article as a standalone task and started thinking in terms of repeatable components.

### A workflow that stays stable

1. **Source material in one place** – I keep all drafts, research links, and keyword notes in a simple Markdown repository. This means the raw content is already structured before it ever touches WordPress.
2. **Front‑matter extraction** – A tiny Python script reads the `---` block at the top of each file and pulls out the title, slug, and primary tag. I use this to auto‑populate the WordPress editor fields rather than copy‑pasting them.
3. **Image handling** – I have a folder of compressed WebP files named to match the post slug. The same script adds a basic `alt` attribute from the heading hierarchy and registers the image via the REST API. No manual media library drag‑and‑drop.
4. **Publish and syndicate** – Once the script confirms all required fields are filled, it hits the `/wp/v2/posts` endpoint. If the post has a “syndicate” tag, a secondary request pushes it to a Buffer queue; otherwise it stays draft‑ready for my review.

### Numbers that matter to me

After I rolled this out, the average time from “ready to publish” to “live on the site” dropped from roughly ninety minutes to under fifteen per article. I’m typically able to keep a backlog of three to five posts in rotation without feeling the pressure to sit down and format each one from scratch. The error rate on missing tags or broken image paths fell below two percent, which is a noticeable improvement over the manual stretch.

### The honest trade‑off

The upfront time investment to write and debug the script was significant – roughly a full weekend of focused work. After that, the system runs on its own, but I’ve found that nuanced tone adjustments still require a quick human glance. Automation excels at the structural heavy lifting, but the final polish of voice and argumentation is something I still do myself.

*If you’re curious about the exact script I use or how I structure the front‑matter, feel free to ask – I’m happy to share the file layout that’s kept this running smoothly for years.*
# Streamlining WordPress Publishing with Structured Automation

I first grew frustrated with the hours I was losing to repetitive formatting, tag insertion, and cross‑post scheduling. The turning point came when I stopped treating each article as a standalone task and started thinking in terms of repeatable components.

### A workflow that stays stable

1. **Source material in one place** – I keep all drafts, research links, and keyword notes in a simple Markdown repository. This means the raw content is already structured before it ever touches WordPress.
2. **Front‑matter extraction** – A tiny Python script reads the `---` block at the top of each file and pulls out the title, slug, and primary tag. I use this to auto‑populate the WordPress editor fields rather than copy‑pasting them.
3. **Image handling** – I have a folder of compressed WebP files named to match the post slug. The same script adds a basic `alt` attribute from the heading hierarchy and registers the image via the REST API. No manual media library drag‑and‑drop.
4. **Publish and syndicate** – Once the script confirms all required fields are filled, it hits the `/wp/v2/posts` endpoint. If the post has a “syndicate” tag, a secondary request pushes it to a scheduling queue; otherwise it stays draft‑ready for my review.

### Numbers that matter to me

After I rolled this out, the average time from “ready to publish” to “live on the site” dropped from roughly ninety minutes to under fifteen per article
