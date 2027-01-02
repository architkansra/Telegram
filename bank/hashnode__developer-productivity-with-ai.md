# Developer productivity with AI

# Developer Productivity with AI

I have been using AI code assistants in my daily workflow for years, and here's what I've learned.

## Tool setup

1. Install GitHub Copilot in Visual Studio Code.  
2. Enable the “suggest as you type” option in the settings panel.  
3. Connect the extension to your GitHub account and select the model version you prefer.  

## Workflow steps

- Write a short comment describing the function you need, for example `# calculate factorial`.  
- The assistant will propose a complete implementation within a few seconds.  
- Accept the suggestion with `Tab` or reject it with `Esc`.  
- Run the unit tests immediately; the assistant often flags syntax errors before you compile.  

## Measurable impact

In a project where I wrote 5,000 lines of JavaScript, the AI assistant reduced the time spent on repetitive boilerplate by approximately 30 %. The average number of keystrokes per function dropped from 45 to 30, and the overall commit frequency increased by one extra commit per day.

## Honest limitation

The trade‑off is that the suggestions can be inaccurate in niche domains such as embedded Rust code; you may need to edit up to 40 % of the generated lines to make them compile. This extra manual review can offset the time saved in more common languages.
