# Developer productivity with AI

# How I Let AI Write the Boring Parts of My Code

I used to spend Tuesday mornings writing the same boilerplate: controller methods, validation rules, and the repetitive glue code that connects a frontend form to a database row. It was necessary work, but it wasn't the work that made me better at my job. About two years into using AI in my editor, I stopped writing that stuff by hand. I didn't stop reviewing it, and I didn't stop understanding it—I just stopped typing it.

Here is how I actually use AI in my daily workflow, with the numbers I tracked and the one trade-off I still live with.

## 1. I start with the test, not the implementation

When I need a new utility function, I write the test case first. Then I open the chat panel in my editor and paste the test along with a one-sentence description of the edge cases I care about.

Example:

```python
def test_calculate_shipping_remote_zone():
    order = Order(total=120.00, destination="AK", weight=2.5)
    assert calculate_shipping(order) == 18.50
```

I ask the AI to implement `calculate_shipping` so that this test passes. It usually returns a draft in under ten seconds. I copy it into my file, run the test suite, and fix the three or four things it got wrong—usually a missing import, a hardcoded tax rate, or an off-by-one error in the weight bracket.

Before I did this, writing the function and its tests took me about twenty minutes. Now it takes five, and most of that time is spent reading the AI's output rather than typing it.

## 2. I feed it stack traces, not vague descriptions

When a production error hits, I used to read the log, guess at the cause, and add print statements until something clicked. Now I copy the full stack trace and the surrounding request context into the AI chat window and ask it to suggest the three most likely root causes.

It is wrong about half the time. But it is right often enough that I no longer start from a blank screen. I treat its suggestions as a hypothesis list, not a diagnosis. I verify each one against the actual code before I change anything.

This cut my average debugging time for routine null-reference and type-mismatch errors from forty minutes to roughly twelve.

## 3. I use it to translate legacy code I am afraid to touch

Every codebase has that one module from 2018 that nobody wants to refactor. It works, but it is undocumented and the variable names are single letters.

I paste a 200-line function into the chat and ask for a plain-English explanation of what each block does, followed by a refactored version with clearer names and extracted methods. I do not replace the original file with the AI's output. Instead, I use the explanation to write my own tests, then I refactor the original code by hand while the AI's version sits in a side panel as a reference.

The AI version is usually 30 percent shorter than the original, but it is also 30 percent more likely to use an API call that does not exist in our locked dependency versions. I treat it as a sketch, not a blueprint.

## 4. I automate commit messages and changelog entries

I write the code, stage the changes, and then run a small script that pipes the diff into an AI prompt asking for a conventional commit message. It returns something like:

```
fix(api): handle missing shipping zone for non-contiguous states
```

I edit it if it is vague, but it saves me from staring at a blank commit message for two minutes every time I save work. Over a week, that is fifteen minutes reclaimed. Over a year, it is thirteen
