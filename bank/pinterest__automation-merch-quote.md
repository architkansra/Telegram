# Automation merch quote

# How I Automated My Merchandise Quote System (And Why You Should Too)

When I first started my merchandise business, I spent thirty minutes per quote manually calculating costs, margins, and shipping options. That meant maximum of four custom quotes per hour while juggling inventory management and customer service.

Here's exactly how I built a complete automation system using tools that cost under $50 a month:

## The Tools I Used

**Google Sheets + Apps Script** - Free tier handles up to 10,000 requests monthly. I wrote a JavaScript function that pulls real-time fabric prices from supplier APIs and applies my markup rules.

**Zapier Pro** - $39/month plan connects my quote form to email sequences and inventory updates. It processes about 1,500 quotes monthly without hitting limits.

**Printful API Integration** - Free to connect, gives live production costs and shipping times to 20 countries automatically.

## Step-by-Step Setup

1. **Create your base spreadsheet** with columns: Item Code, Base Cost, Markup Percentage, Customer Location, Final Price. I keep mine in a Google Sheet named "Quote-Calculator-2024" so I can reference it across projects.

2. **Build the calculation script** using this template:
```javascript
function calculateQuote(itemCode, region) {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('MasterData');
  const data = sheet.getDataRange().getValues();
  
  for (let i = 1; i < data.length; i++) {
    if (data[i][0] === itemCode) {
      let price = data[i][1];
      let markup = data[i][2];
      let finalPrice = price * (1 + markup);
      
      // Regional adjustments
      if (region === 'EU') finalPrice *= 1.25;
      
      return Math.round(finalPrice * 100) / 100;
    }
  }
  return 'Item not found';
}
```

3. **Deploy as web app** going to Publish > Deploy as Web App > Execute the app as "Me" and making it accessible to "Anyone" with the link.

4. **Connect your order form** using Zapier's Google Forms trigger. Map fields to automatically populate the spreadsheet and send confirmation emails.

5. **Set up error handling** with this simple log function I created:
```javascript
function logError(errorType, timestamp, orderData) {
  const logSheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('ErrorLog');
  logSheet.appendRow([errorType, timestamp, JSON.stringify(orderData)]);
}
```

## Results After Six Months

My quote processing dropped from 30 minutes to 47 seconds. Customer satisfaction increased because I provide accurate pricing immediately instead of promising 24-hour turnaround. I handle 80% more orders weekly without adding staff.

The trade-off? When suppliers change their pricing structure, I need to manually update my spreadsheet formulas. I've had to rebuild the system twice in four years when manufacturers switched to new API formats, which takes about six hours each time.

## Getting Started This Week

Start with one product category rather than your entire catalog. I began with hoodies, then expanded to t-shirts, then accessories. Each category took roughly two hours to set up properly.

Test your automation with friends and family orders before going live with customers. I ran 15 test orders through my system to catch pricing errors before announcing the service publicly.

Keep your backup spreadsheet offline in case of connectivity issues. I maintain a downloadable CSV version updated weekly so I can calculate quotes manually during outages.
