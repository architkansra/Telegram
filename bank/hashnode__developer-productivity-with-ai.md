# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Context

I used to spend hours writing boilerplate before I integrated AI into my editor. Now I write the hard parts myself and let AI handle the repetitive patterns. This is not a guide to replacing your judgment. It is a breakdown of the specific workflow, tools, and numbers I use daily.

## The setup

My primary editor is Cursor with GitHub Copilot enabled for inline completions. I also keep a separate Claude window open for architectural questions and refactoring sessions. I do not use AI to write entire features autonomously. I use it to accelerate the parts I already know how to do.

Here is my standard configuration:

- **Editor:** Cursor (VS Code fork)
- **Inline completion:** GitHub Copilot
- **Chat/refactoring:** Claude via browser or Continue.dev
- **Terminal:** Warp with AI command search enabled

## Step 1: Generate boilerplate, not logic

When I start a new route in an Express application, I type a comment describing the endpoint and let Copilot suggest the skeleton.

```javascript
// POST /api/invoices - validate body, save to DB, return invoice object
```

Copilot usually produces something like this:

```javascript
app.post('/api/invoices', async (req, res) => {
  try {
    const { customerId, items, taxRate } = req.body;
    
    if (!customerId || !items || !Array.isArray(items)) {
      return res.status(400).json({ error: 'Invalid request body' });
    }

    const subtotal = items.reduce((sum, item) => sum + item.price * item.quantity, 0);
    const tax = subtotal * taxRate;
    const total = subtotal + tax;

    const invoice = await Invoice.create({
      customerId,
      items,
      subtotal,
      tax,
      total,
      status: 'pending'
    });

    res.status(201).json(invoice);
  } catch (err) {
    console.error(err);
    res.status(500).json({ error: 'Server error' });
  }
});
```

I accept roughly 70 percent of the structure, then I rewrite the validation logic and error handling to match my project's standards. Writing this from scratch used to take me about 25 minutes. With AI suggestions, I get to a working draft in six or seven minutes.

## Step 2: Turn legacy code into documentation

I inherited a payment processing module with no comments and inconsistent naming. Instead of reading line by line, I paste a 150-line function into Claude and ask:

> Explain what this function does, list every side effect, and identify any edge cases that are not handled.

The response usually gives me a bulleted summary in under a minute. I verify the critical paths against the actual code, then write proper JSDoc comments based on the AI's explanation. This process cut my onboarding time for that module from an afternoon to roughly 40 minutes.

## Step 3: Write tests first with AI assistance

I write the test cases myself because I know the edge cases, but I ask AI to generate the implementation code that satisfies them.

Example test:

```javascript
describe('calculateTotal', () => {
  it('returns 0 for an empty cart', () => {
    expect(calculateTotal([])).toBe(0);
  });

  it('applies tax to the subtotal', () => {
    const cart = [{ price: 100, quantity: 2 }];
    expect(calculateTotal(cart, 0.08)).toBe(216);
  });

  it('rounds to two decimal places', () => {
    const cart = [{ price: 19.995, quantity:
