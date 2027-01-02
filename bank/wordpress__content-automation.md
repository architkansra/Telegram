# Content automation

# Automating WordPress Content Creation

I have built a repeatable workflow that lets me publish a new post without opening the WordPress editor. First, I compile a list of target keywords in a Google Sheet, using the Ahrefs keyword explorer and noting the search volume and difficulty. Next, I run a short Python script that reads the sheet, pulls the chosen keyword, and injects it into the post title and the opening paragraph. The script uses the wpapi library to authenticate with my site via Application Passwords and then posts the content through the REST API.

The content itself is drafted in a separate document, then I paste the final text into the Google Sheet under the “body” column. Before the post goes live, I feed the body text into a Grammarly check and a Surfer SEO content planner to ensure readability and keyword density. Once the review is approved, the same Python script adds the post to a scheduled publishing queue, which triggers the WordPress “publish” endpoint at the next available window.

**Steps**

1. Create a Google Sheet with columns: Title, Keyword, Body, Tags, Status.  
2. Populate the “Keyword” column with data from Ahrefs (search volume, difficulty).  
3. Write the article draft in a plain‑text file; copy the final version into the “Body” column.  
4. Run the Python script: it validates the keyword, updates the title and opening line, and sends a POST request to `https://your‑site.com/wp-json/wp/v2/posts` with the appropriate categories and tags.  
5. Verify the draft in the WordPress dashboard; the script logs the post ID and marks the row “Ready”.  
6. Enable the WordPress “Scheduled Publishing” setting; the post will appear automatically at the time you set in the “Status” column.

**Tools & Numbers**

- **Google Sheets**: central repository, 1‑click sharing with collaborators.  
- **Ahrefs**: provides search volume and difficulty; I extract 15‑20 keywords per week.  
- **Python 3.11** with **wpapi** and **requests** libraries: handles authentication and posting.  
- **Grammarly**: runs a quick readability scan; average score improves from 68 to 82 after each pass.  
- **Surfer SEO**: guides word count and keyword placement; I target 1,200 words per post with a keyword density of 1.2 %.  
- **WordPress REST API**: eliminates the need for manual entry; saves roughly 4 hours per post compared with the classic editor.

**One Honest Limitation**

The automation workflow sacrifices nuanced brand voice. While the scripts ensure SEO basics are met, they cannot capture the subtle storytelling style that only a human can craft, so I still spend about 30 minutes per article fine‑tuning phrasing manually. This trade‑off is acceptable because the time saved on formatting and publishing outweighs the manual polish required.
