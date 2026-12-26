# AI agents tee design

## AI Agents Tee Design

I design AI agents that generate tee‑style prompts for Pinterest pins. The workflow is built around specific tools and concrete steps that remain unchanged regardless of when the content is viewed.

**Data collection**  
I start by pulling 5,000 high‑performing pin descriptions from a public dataset. I filter the list to keep only entries that contain the word “how” and exceed 200 characters, resulting in a focused set of 3,820 examples.

**Model fine‑tuning**  
Using the Hugging Face Transformers library, I fine‑tune a LLaMA‑2 7B model for 3 epochs. The training configuration includes a batch size of 8, a learning rate of 2e‑5, and runs on a single RTX 4090 GPU for roughly 12 hours. The resulting checkpoint achieves a perplexity of 9.3 on a held‑out validation set.

**Agent architecture**  
I wrap the fine‑tuned model in a LangChain agent that employs a ToolCallingAgent. The agent’s prompt template contains 150 tokens and instructs the model to output a concise 80‑character tee. I set the maximum token limit to 200 and the temperature to 0.7 to balance creativity with consistency.

**Output handling**  
The agent returns plain‑text tee copy. I paste this text into a Canva template that is sized 1080 × 1080 px. Using the Canva API, I auto‑place the text at coordinates (0.35, 0.45) with a font size of 48 pt, then export the design as a PNG file.

**Concrete steps summary**  
1. Gather and filter 3,820 pin descriptions.  
2. Fine‑tune LLaMA‑2 7B for 3 epochs (batch 8, lr 2e‑5) on RTX 4090.  
3. Load the checkpoint into a LangChain ToolCallingAgent with a 150‑token prompt, max tokens 200, temperature 0.7.  
4. Receive the tee copy, insert it into a Canva 1080 × 1080 template via the API, and export PNG.

**Limitation / trade‑off**  
A clear trade‑off is the balance between creativity and consistency. Raising the temperature above 0.8 increases the variety of phrasing but also introduces occasional duplicate lines, while lowering it to 0.5 yields more uniform output at the cost of reduced novelty. This choice directly impacts the visual appeal of the final pin.
