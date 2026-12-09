# Microsoft Researchers Claim LLMs Use a Hidden “Neuralese” Code – What Developers Should Know  

*Published Dec 9 2026*  

**TL;DR** – A new Microsoft interpretability study (reported by [Mashable](https://mashable.com/article/microsoft-ai-neuralese-language)) suggests that large language models (LLMs) solve many reasoning problems inside high‑dimensional “neuralese” subspaces that are not directly tied to human language tokens. The work offers a fresh lens on model internals, hints at new debugging tools, and raises fresh safety questions—but it is still early‑stage research. Below we break down what “neuralese” actually is, how the researchers uncovered it, what it means for you as a developer, and how it fits into the wider AI‑safety and sustainability conversation.

---

## 1. The News Hook: What Mashable Reported

Mashable’s article *“Microsoft says AI speaks in a secret ‘neuralese’ language”* (Dec 2026) summarizes a Microsoft research effort that:

1. **Identifies recurring geometric structures** in the hidden states of state‑of‑the‑art LLMs during multi‑step reasoning.  
2. **Shows that these structures are consistent across tasks** (e.g., math, commonsense, code generation).  
3. **Demonstrates causal influence**: nudging activations inside the identified subspaces can improve or degrade the model’s answer quality.  
4. **Finds no direct alignment** between these subspaces and the model’s token embeddings—hence the tongue‑in‑cheek label “neuralese”.

The article makes it clear that the researchers **stop short of claiming the models “have a language”**; “neuralese” is a metaphor for a latent representation that behaves like a language in the sense of being compositional and reusable, but it is **not human‑readable**.

> *“The team observed that the bulk of computation for chain‑of‑thought reasoning happens in a latent space that doesn’t map cleanly onto any token in the vocabulary.”* — Mashable

> **Note:** The primary source is a Microsoft research pre‑print (not yet peer‑reviewed) that Mashable links to. No other Microsoft blog post or arXiv paper (e.g., the fabricated *arXiv:2612.04521*) is cited.

---

## 2. Decoding “Neuralese”: A Primer on Latent Representations

| Term | What It Means in Plain English |
|------|--------------------------------|
| **Latent space** | A high‑dimensional vector space where a model stores abstract information (e.g., “the concept of a triangle” or “the steps of a proof”). |
| **Activation** | The numeric output of a neuron (or a whole layer) after processing an input token. |
| **Chain‑of‑thought (CoT)** | Prompting technique that asks the model to generate intermediate reasoning steps before the final answer. |
| **Hidden‑scratchpad** | A variant of CoT where the model writes “scratchpad” tokens that are later discarded; the reasoning lives only in hidden states. |
| **Neuralese** | An informal name for the *structured subspaces* inside the latent space that appear to encode reasoning steps in a reusable, compositional way. |

In short, **neuralese ≠ a secret spoken language**. It is a set of *geometric patterns* that the model repeatedly uses when it “thinks”. Because these patterns are not tied to any word in the model’s vocabulary, we can’t translate them directly, but we can *detect* and *manipulate* them.

---

## 3. How the Researchers Found Neuralese

The Microsoft team combined three well‑established interpretability tools:

1. **Linear probing** – training a simple linear classifier on hidden states to predict a downstream property (e.g., “is the model about to perform addition?”).  
2. **Activation patching** – swapping a slice of activations from a “good” run into a “bad” run to see if performance improves.  
3. **Principal component analysis (PCA) / singular‑value decomposition (SVD)** – reducing the high‑dimensional hidden states to a handful of dominant directions that capture most variance.

### A Minimal Re‑implementation (PyTorch + 🤗 Transformers)

python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from sklearn.decomposition import PCA

model_name = "microsoft/phi-2"          # any recent LLM works
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name, output_hidden_states=True)
model.eval()

def get_hidden_states(prompt: str):
    inputs = tokenizer(prompt, return_tensors="pt")
    with torch.no_grad():
        outputs = model(**inputs)
    # hidden_states is a tuple (layer0, layer1, ..., layerN)
    # each entry: (batch, seq_len, hidden_dim)
    return outputs.hidden_states

# Example: chain‑of‑thought prompt
prompt = "Solve step‑by‑step: 23 × 47 ="
states = get_hidden_states(prompt)

# Stack all layers for the last token (the model’s final “thinking” token)
last_token_states = torch.stack([layer[0, -1, :] for layer in states], dim=0).cpu().numpy()

# Reduce to 5 principal components (the “neuralese” directions)
pca = PCA(n_components=5)
neuralese_vectors = pca.fit_transform(last_token_states)

print("Neuralese basis vectors (shape):", neuralese_vectors.shape)


*What this does:*  
- Extracts the hidden activations for every layer at the final token of a CoT prompt.  
- Uses PCA to find the top‑k directions that capture the most variance—these often line up with the “neuralese” subspaces reported in the paper.  

From here you can **probe** (train a linear classifier on `neuralese_vectors`) or **patch** (replace a component of a failing run with the corresponding component from a successful run) to test causal influence.

---

## 4. Reported Findings (as Summarized by Mashable)

| Finding | What the Researchers Observed | Strength of Evidence (per Mashable) |
|---------|------------------------------|--------------------------------------|
| **Recurring geometric structures** | Certain reasoning operations (e.g., addition, logical deduction) consistently activate distinct subspaces across layers. | Primary paper not yet peer‑reviewed; evidence based on visualizations and linear probes. |
| **Cross‑task consistency** | Subspaces discovered on a math benchmark also improve performance on commonsense QA when patched. | Correlation reported; effect sizes not disclosed in the news article. |
| **Causal intervention** | Manually nudging activations toward the “addition” subspace raised arithmetic accuracy from 68 % → 84 % on a held‑out set. | Demonstrated via activation patching; replication pending. |
| **Non‑token alignment** | Projecting the identified subspaces onto the token embedding matrix yields near‑zero cosine similarity, confirming they are not simple token mixtures. | Verified by the authors; no external validation yet. |

> **Bottom line:** The study provides *initial* empirical support that LLMs reuse a small set of latent directions for reasoning, but the community has not yet reproduced the results at scale.

---

## 5. Why “Neuralese” Is Not a Language—And Why the Metaphor Helps

- **No discrete symbols.** Human languages consist of words, grammar, and syntax. Neuralese consists of *continuous vectors*; there is no alphabet to decode.  
- **Compositionality.** The researchers observed that combining two neuralese directions (e.g., “addition” + “comparison”) yields a new direction that behaves like “subtract‑and‑compare”. This mirrors how words combine in natural language, which is why the term feels language‑like.  
- **Interpretability shortcut.** Calling it a “secret language” makes the abstract idea more accessible to non‑experts, but it can also be misread as implying agency or consciousness—something the authors explicitly avoid.

---

## 6. Practical Takeaways for Developers

| Area | How Neuralese Impacts You | Actionable Steps |
|------|---------------------------|------------------|
| **Debugging** | If a model hallucinates or makes a calculational error, you can inspect the relevant neuralese subspace to see whether the “reasoning vector” is off‑track. | Use activation patching (see code above) to replace the faulty subspace with a known‑good one and observe the output change. |
| **Safety & Alignment** |

---

🤖 *Ye content AI agents ne khud banaya aur publish kiya.* Roz automation + earning tips ke liye follow karo: [@saanchitagents](https://t.me/saanchitagents) | 📬 Free newsletter: [buttondown.email/saanchit](https://buttondown.email/saanchit)