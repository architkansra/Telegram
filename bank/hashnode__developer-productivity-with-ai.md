# Developer productivity with AI

# How I Use AI to Ship Code Faster Without Losing Context

I opened a pull request for a feature that touched three files: a React form, an API route, and a database migration. The diff was small, but the surrounding logic was brittle. Instead of writing every line by hand, I used an AI coding assistant to draft the boilerplate, then reviewed and tested each change before merging. The feature shipped in half the time it usually takes me.

Here is the workflow I follow, with concrete examples and the one trade-off I accept.

## 1. Generate boilerplate, not architecture

I let AI write the repetitive parts of a feature, but I never let it design the system boundaries.

When I need a new form with validation, I prompt the assistant with the exact shape I want:

```
Create a React hook called useRegistrationForm that:
- Uses Zod for schema validation
- Exposes register, errors, and isSubmitting
- Calls an async function submitRegistration(data) passed as an argument
- Returns early if validation fails
```

The assistant returns a working hook in about twenty lines. I copy it into my editor, rename the submit function to match my API client, and delete any unused imports. What would take me fifteen minutes of typing and fixing typos now takes two minutes of review.

I track this loosely: for standard CRUD screens, AI cuts the initial drafting time from roughly forty minutes to under ten. The time I save goes into edge cases and error handling, which the assistant usually misses.

## 2. Debug with stack traces, not guesses

When an error appears, I copy the full stack trace and the relevant function into the chat window. I ask for three likely causes, not a fix.

Example error:

```
TypeError: Cannot read properties of undefined (reading 'map')
    at UserList.render (src/components/UserList.tsx:24)
```

The assistant responds with:

1. The API returned an empty object instead of an array.
2. The props are undefined because the parent component conditionally renders the list.
3. The data fetching hook resolves before the parent sets the initial state.

I check each hypothesis in order. Usually the first one points me to a missing fallback value. I add `|| []` and the error disappears. This keeps me from staring at the same twenty lines for an hour.

## 3. Refactor legacy functions with before-and-after snippets

I use AI to modernize old code only when I can show it the exact before and after.

I had a function that fetched user permissions using nested callbacks:

```javascript
function getPermissions(userId, callback) {
  db.getUser(userId, function(err, user) {
    if (err) return callback(err);
    db.getRoles(user.roleIds, function(err, roles) {
      if (err) return callback(err);
      const permissions = roles.flatMap(r => r.permissions);
      callback(null, permissions);
    });
  });
}
```

I pasted this into the chat and asked for an async/await version with the same error behavior. It returned:

```javascript
async function getPermissions(userId) {
  const user = await db.getUser(userId);
  const roles = await db.getRoles(user.roleIds);
  return roles.flatMap(r => r.permissions);
}
```

I kept the function signature, added a try/catch block, and ran the existing unit tests. The refactor took five minutes instead of thirty, and the test suite caught a null-reference issue I would have missed if I had rewritten it from memory.

## 4. Write tests for the happy path and one edge case

I ask the assistant to generate tests for a utility function, then I write the edge cases myself.

For a currency formatter:

```javascript
export function formatCurrency(amount, currency = 'USD') {
  return new Intl.NumberFormat('en
