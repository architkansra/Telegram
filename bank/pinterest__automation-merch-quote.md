# Automation merch quote

# How to Build an Automated Merch Quote System That Actually Prints

I used to spend hours manually calculating costs for custom t-shirts, mugs, and hoodies for my clients. I’d open a spreadsheet, look up the current price of a blank garment, add the printing cost, apply a markup, and then hope I didn’t make a math error. It was tedious, and it killed my momentum.

Last year, I built a simple automated quote generator using Python and the Printful API. It changed everything. Now, when a client sends me a design, the system pulls the base cost, adds my profit margin, and spits out a professional PDF quote in under ten seconds.

Here is exactly how I set it up, the tools I used, and one trade-off you need to watch out for.

## The Tools I Use

1.  **Python 3.9+**: I chose Python because it has excellent libraries for handling JSON and making HTTP requests.
2.  **Printful API**: I use Printful as my print-on-demand provider. Their API is well-documented and reliable.
3.  **Flask**: A lightweight web framework to create a simple interface where I can input design details and get the quote.
4.  **Jinja2**: For generating the HTML template of the quote.
5.  **WeasyPrint**: To convert the HTML quote into a clean, professional PDF.

## Step-by-Step Setup

### 1. Get Your API Key
Sign up for a Printful account and generate an API key from your dashboard. Store this key securely. I use environment variables so I don’t hardcode it into my script.

### 2. Create the Quote Logic
I wrote a Python function that takes three inputs: product type (e.g., t-shirt), size, and quantity. It calls the Printful API to get the base price, then applies my markup.

```python
import requests

def get_product_price(product_type, size, quantity):
    base_price = get_base_price_from_api(product_type, size)
    markup = 0.3  # 30% markup
    total = base_price * quantity * (1 + markup)
    return total
```

### 3. Generate the PDF
I use Jinja2 to create an HTML template that looks like a professional invoice. Then, I use WeasyPrint to convert that HTML into a PDF. This ensures the quote looks consistent every time.

```python
from jinja2 import Template
from weasyprint import HTML

template = Template("""
<h1>Custom Merch Quote</h1>
<p>Product: {{ product }}</p>
<p>Quantity: {{ quantity }}</p>
<p>Total: ${{ total }}</p>
""")

html = template.render(product="T-Shirt", quantity=10, total=150.00)
HTML(string=html).write_pdf("quote.pdf")
```

### 4. Automate the Workflow
I set up a simple Flask route that accepts POST requests with design details. When a client submits their order, the system automatically generates the quote and emails it to them.

## The Trade-Off

The biggest limitation I’ve encountered is **inventory sync**. Printful’s API updates inventory levels, but there can be a delay of up to 24 hours. If a client orders a specific size that is out of stock, the system might still generate a quote for it. I’ve learned to add a disclaimer in my quotes: *“Inventory subject to change. We will confirm availability before production.”*

This small step has saved me from over-ordering and disappointed customers.

## Why This Works

-   **Speed**: Quotes are generated in seconds, not hours.
-   **Accuracy**: No more manual math errors.
-   **Professionalism**: Consistent, branded PDFs build trust.

If you’re tired of manual quoting, this system is worth the initial setup time. It pays for itself in just a few orders.
