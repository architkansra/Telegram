# Automation merch quote

## Automation Merch Quote

I begin by collecting the core message for the merch quote. In a Google Sheet I create a column for each variation, numbering the rows from 1 to 50 and filling the adjacent column with the exact phrasing I want to display.  

Next, I write a short Google Apps Script that randomly selects a row, copies the text, and pastes it into a pre‑made Canva template. The script runs on a schedule that I set once, so the selection process is fully automated.  

I open the Canva template and confirm the canvas size is 1080 × 1350 px, which matches the standard Pinterest pin dimension. I set the resolution to 300 dpi to keep the image crisp on mobile screens.  

In the design, I add a text box and configure the following properties:  

- Font: Montserrat Bold  
- Size: 60 pt  
- Color: #212121 (dark charcoal)  
- Line spacing: 1.2  
- Horizontal alignment: center  

To improve readability on small screens, I apply a subtle drop shadow: opacity 15 %, blur 5 px, offset 2 px down and 2 px right.  

I choose a background color of pure white (#FFFFFF) and add a thin accent bar at the bottom in #FF6F61 (coral) that spans 10 % of the height. This accent provides a pop of color without distracting from the quote.  

After the text is in place, I export the design as a PNG file with a transparent background. The file size stays under 500 KB, which keeps loading times fast when the pin is shared.  

To streamline publishing, I export the PNGs to a folder that is linked to a Tailwind CSV file. The CSV contains the image URL, a short description, and a set of relevant hashtags. I run a batch upload script that reads the CSV and schedules the pins for publication. This automation reduces the manual steps from hours to minutes.  

**Limitation / trade‑off:**  
The automated workflow tends to generate generic phrasing because the script selects text from a fixed list. While the visual design is consistent, I must review each pin manually to ensure the quote feels authentic and resonates with the target audience, which adds a small but necessary manual checkpoint.
