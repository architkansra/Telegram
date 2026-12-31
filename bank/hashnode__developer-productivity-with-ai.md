# Developer productivity with AI

# Stop Chasing Hype: How I Actually Use AI to Code Faster (Without Losing My Mind)

I used to think AI coding assistants were magic wands. I’d paste a prompt, hit enter, and expect a production-ready microservice to materialize. It didn’t work. Not because the AI was bad, but because I was using it wrong. I was treating it like a junior developer who needed hand-holding, rather than a senior engineer who just needed clear context.

Here is the exact workflow I use to double my coding speed, the specific tools I rely on, and the one major trade-off I had to accept to make it work.

## The Core Philosophy: Context is King

The biggest mistake developers make is asking AI to "write a function." That’s too vague. AI needs constraints. It needs to know the library, the expected input/output types, and the edge cases.

My process starts with **context setting**. Before I ask for code, I paste the relevant interface definitions, type signatures, or even a snippet of the existing codebase into the chat. I don’t dump the whole repository; I dump the *relevant* parts. This reduces hallucinations and ensures the generated code fits into my existing architecture.

## The Toolkit: What I Actually Use

I don’t use every AI tool out there. I stick to a small, integrated stack that minimizes friction.

1.  **Cursor (or VS Code with GitHub Copilot):** I use Cursor as my primary editor because it allows me to reference my entire codebase with the `@codebase` command. This is a game-changer. Instead of manually copying files, I can ask, "Where is the authentication logic defined?" and it pulls the exact file.
2.  **Postman for API Testing:** When AI generates an API endpoint, I immediately test it in Postman. I don’t trust the code until I see the response.
3.  **Jira or Linear for Task Tracking:** AI doesn’t know my business logic. I use AI to generate the *code*, but I use Jira to track the *requirements*. I paste the Jira ticket description into the AI prompt to ensure alignment.

## A Concrete Example: Building a REST Endpoint

Let’s say I need to build a simple user registration endpoint. Here’s how I do it, step-by-step:

1.  **Define the Interface:** I create a TypeScript interface for the user object.
    ```typescript
    interface User {
      id: string;
      email: string;
      password: string;
      createdAt: Date;
    }
    ```
2.  **Prompt the AI:** I don’t just say "create a registration endpoint." I say:
    > "Create a POST endpoint `/api/register` using Express.js. It should accept a JSON body with `email` and `password`. Hash the password using `bcrypt` with 10 rounds. Save the user to a MongoDB collection named `users`. Return a 201 status with the user object (excluding the password) on success. Handle duplicate email errors."
3.  **Review and Refine:** The AI generates the code. I review it. I notice it doesn’t handle validation for email format. I ask: "Add Zod validation for the email field."
4.  **Test:** I run the endpoint in Postman. It works.

## The Trade-Off: You Must Read the Code

The biggest limitation of AI-assisted coding is **complacency**. When you rely on AI to write code, you stop reading it. You assume it’s correct because it looks professional.

I’ve had bugs slip into production because I didn’t read the AI-generated code carefully. The AI might use a deprecated library method or introduce a subtle security flaw.

**My solution:** I treat AI-generated code as a *draft*, not a final product. I read every line. I ask myself, "Would I have written this?" If the answer is no, I investigate why. This forces me to stay engaged with the codebase and ensures I understand what the AI is doing.

## Why This Works for Evergreen Content

This approach isn’t tied to a specific AI model or version. Whether you’re using GPT-4, Claude, or an open-source model, the principles remain the same:

*   **Context matters:** Provide clear, specific instructions.
*   **Iterate:** Don’t expect perfection in one shot. Refine the prompt.
*   **Verify:** Always test the output.

AI won’t replace developers, but developers who use AI effectively will replace those who don’t. The key is to use AI as a force multiplier, not a crutch.

## Final Thoughts

Developer productivity with AI isn’t about writing less code; it’s about writing *better* code faster. It’s about reducing the cognitive load of remembering every library method and focusing on the architecture and logic.

Start small. Pick one task, use AI to help you, and review the output carefully. Over time, you’ll develop a rhythm that works for you. And remember: the AI is only as good as the context you provide. Be specific, be clear, and always verify.
