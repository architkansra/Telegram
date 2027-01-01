# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Control

I opened a pull request with 400 lines of changes. Half of it was boilerplate I had written a dozen times before: form validation schemas, API route handlers, and repetitive test cases. The other half was actual logic. I used AI for the boilerplate and reviewed everything else myself. That split is the core of my workflow.

Here is how I integrate AI into daily development, the specific tools I reach for, and where I draw the line.

## Inline autocomplete for repetitive code

I use GitHub Copilot in VS Code for inline suggestions. When I start typing a React component, it often proposes the full prop interface and default export before I finish the function name.

Example:

```tsx
interface UserCardProps {
  user: User;
  onEdit: (id: string) => void;
}

export default function UserCard({ user, onEdit }: UserCardProps) {
  return (
    <div className="card">
      <h2>{user.name}</h2>
      <button onClick={() => onEdit(user.id)}>Edit</button>
    </div>
  );
}
```

I accept roughly 40 to 60 percent of inline suggestions. The rest I delete or rewrite. The key is treating autocomplete as a fast first draft, not a final answer. I never tab-complete a block and move on without reading it.

## Chat-driven refactoring

For structural changes, I use Cursor’s chat panel (Cmd+K or Ctrl+K). I select a block of code and give it a specific instruction rather than a vague request.

Bad prompt: "Make this better."

Good prompt: "Extract the date-formatting logic into a pure utility function called `formatDateISO`. Add JSDoc. Keep the existing component unchanged otherwise."

The tool returns a diff. I review the diff, apply it, then run the existing test suite. If the tests pass and the behavior is identical, I commit. If the AI renamed a variable I intended to keep public, I revert that specific hunk.

This approach cuts the time I spend on mechanical refactoring by about half. A function that used to take me twenty minutes to restructure safely now takes five to eight minutes, including review.

## Debugging with stack traces

When I hit an error I do not recognize, I copy the full stack trace and the relevant file into a chat window. I ask: "What are the most likely causes of this error in a Node.js Express route? List them from most to least probable."

The AI often suggests causes I overlooked, such as a missing `await` or an undefined environment variable. I use its list as a checklist, not a diagnosis. I still verify each hypothesis against the actual code and logs.

One rule: I never paste production secrets, API keys, or customer data into the chat. I sanitize the stack trace first.

## Writing tests faster

I use AI to generate the scaffolding for unit tests, then I write the assertions myself.

If I have this function:

```ts
export function calculateTotal(items: PriceItem[], taxRate: number): number {
  const subtotal = items.reduce((sum, item) => sum + item.price, 0);
  return subtotal * (1 + taxRate);
}
```

I prompt: "Write 4 Jest test cases for `calculateTotal`: empty array, single item, multiple items, and negative tax rate. Use `describe` and `it` blocks."

The AI gives me the structure. I fill in the expected values and edge cases. I find this especially useful for getting the boilerplate right—import statements, mock setup, and test naming—so I can focus on the logic being tested.

## Explaining unfamiliar code

When I join a codebase or revisit a module I have not touched
