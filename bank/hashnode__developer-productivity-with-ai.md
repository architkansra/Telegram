# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I used to spend afternoons writing the same boilerplate for API endpoints: validation schemas, error handlers, and database queries. Now I paste a schema into an AI chat and get a working route in seconds. The time I save goes into edge cases and integration tests instead of repetitive typing.

Here is the workflow I actually use, with the tools and numbers that have held up across projects.

## 1. Boilerplate and scaffolding

I start most features by describing the endpoint or component in plain language and asking the AI to generate the first draft.

**Example:** I need a REST route that creates a user, validates email uniqueness, hashes the password, and returns a JWT. I paste my database schema into the chat and ask for a Node.js route using Express and Prisma.

The AI returns something like:

```javascript
router.post('/users', async (req, res) => {
  const { email, password } = req.body;

  const existing = await prisma.user.findUnique({ where: { email } });
  if (existing) {
    return res.status(409).json({ error: 'Email already registered' });
  }

  const hashed = await bcrypt.hash(password, 12);
  const user = await prisma.user.create({
    data: { email, password: hashed },
  });

  const token = jwt.sign({ userId: user.id }, process.env.JWT_SECRET, {
    expiresIn: '7d',
  });

  res.status(201).json({ user: { id: user.id, email }, token });
});
```

I copy it into my editor, then immediately fix three things: the error message format, the password field exposure in the response, and the JWT expiration to match my security policy. What used to take me twenty minutes now takes three minutes of drafting and five minutes of review.

I track this loosely: across a typical feature branch, AI-generated scaffolding cuts my initial write time by roughly 30 to 40 percent. The time saved is not free; I spend it reviewing the output line by line.

## 2. Reading legacy code

When I inherit a codebase with poor documentation, I feed a single file or function to the AI and ask it to explain the control flow.

**Prompt pattern:** "Explain what this function does, line by line. Identify side effects, assumptions about input data, and any unclear variable names."

For a 150-line data-transformation script, the AI usually produces a bullet-point summary in under a minute. I use that summary to write a markdown doc for my team. I do not trust it blindly. If the function touches financial calculations or authentication, I trace the logic manually against the AI’s explanation before I commit anything.

This works best when I isolate small units. Dumping an entire 2,000-file monorepo into a chat window produces hallucinated connections and missed context.

## 3. Writing tests

I write the implementation first, then ask the AI to generate test cases based on the function signature and docstring.

**Example function:**

```typescript
export function calculateDiscount(price: number, tier: string): number {
  const rates: Record<string, number> = {
    standard: 0,
    silver: 0.05,
    gold: 0.1,
    platinum: 0.15,
  };
  const rate = rates[tier] ?? 0;
  return Math.round((price * (1 - rate)) * 100) / 100;
}
```

I ask for Jest tests covering valid tiers, invalid tiers, zero price, and negative price. The AI returns a describe block with eight test cases. I run them, find that negative price returns a negative discount (a bug I had not considered
