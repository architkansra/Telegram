# Developer productivity with AI

# AI in My Developer Workflow: What Actually Saves Time

I used to spend hours writing the same boilerplate for every new feature: interface definitions, error-handling wrappers, test stubs. It was necessary work, but it rarely required real thinking. I started handing that layer to AI, and my output changed.

Here is how I use AI in daily development, the specific steps I follow, and where I draw the line.

## 1. Generate scaffolding, not architecture

When I start a new service, I prompt the AI for the skeleton only. I never ask it to design the system.

Example prompt I reuse:

> Create a Go service with a POST /users endpoint. Use the standard library net/http. Include a User struct with ID, email, and created_at fields. Return JSON. Add basic input validation for email format. Do not include external frameworks.

What comes back is usually 60 to 80 lines. I paste it into a scratch file, review it line by line, then move the pieces I need into the real project. This cuts the time from "empty folder to first compile" from roughly 30 minutes down to about 5 minutes.

I do not let AI choose my folder structure, database schema, or auth strategy. Those decisions still live in my head because they affect how the code evolves six months later.

## 2. Use inline autocomplete for repetitive patterns

I keep an AI pair-programmer active in my editor while I write. It works best when I am repeating a pattern I already know.

For example, if I am writing a React component and need a useEffect that fetches data:

```tsx
useEffect(() => {
  let cancelled = false;

  const fetchData = async () => {
    try {
      const res = await fetch(`/api/items?id=${itemId}`);
      if (!res.ok) throw new Error('Failed to fetch');
      const json = await res.json();
      if (!cancelled) setData(json);
    } catch (err) {
      if (!cancelled) setError(err.message);
    }
  };

  fetchData();
  return () => { cancelled = true; };
}, [itemId]);
```

I write the first line, accept the suggestion, then modify the endpoint and state names. The AI handles the cleanup function and the loading/error state boilerplate. I still write the business logic inside the try block myself.

I treat every suggestion as a draft. If the code compiles but I do not understand why it works, I delete it and write it out longhand.

## 3. Debug stack traces with context, not guesses

When an error appears in production logs, I copy the full stack trace and the surrounding function into a chat window with this framing:

> Here is a stack trace from a Node.js service. The error is `TypeError: Cannot read property 'map' of undefined`. The function receives `res` from an external API. Suggest three defensive checks to add before the map call, and explain which one prevents this exact crash.

The AI usually suggests optional chaining, a default empty array, and an early return with a 400 status. I pick the one that matches the API contract I already defined.

This step saves time because I do not have to reproduce the bug locally to see the shape of the failure. But I never paste secrets, user data, or internal endpoints into the chat window.

## 4. Refactor legacy code in small slices

I have a rule: AI refactors one function at a time, never an entire file.

If I find a 200-line function that handles validation, transformation, and database insertion, I copy just that function and ask:

> Split this into three functions: validateInput, transformPayload, and insertRecord. Keep error handling explicit. Do not change behavior.

I review the output, run
