# Studying Operations Research with an AI Assistant

LLMs such as Claude are excellent study partners for OR — *if* you use them for what they do well
and check what they do badly.

## What they do well
* Explaining a concept in several ways ("explain complementary slackness with the bakery example").
* Critiquing a formulation you wrote ("which constraint is missing?").
* Writing and debugging Python/PuLP code.
* Generating *new practice problems* similar to a textbook problem set.
* Translating between notations (Taha's tableau vs. Hillier & Lieberman's).

## What they do badly
* Long arithmetic (simplex pivots, MODI potentials, Bayes tables) — slips are common.
* Silently adding assumptions to ambiguous text.
* Remembering exact textbook problem numbers or page numbers — always check the book.

## Prompt patterns that work
| Goal | Prompt |
|------|--------|
| Tutor | "I'm studying Taha's chapter on duality. Ask me 5 questions of increasing difficulty, one at a time, and wait for my answer." |
| Critic | "Here is my formulation and the problem text. List errors only. Do not solve." |
| Generator | "Write a new transportation problem with 3 sources and 4 destinations that is degenerate under the NW corner rule. Give the data only." — then solve it with `orlib`. |
| Code reviewer | "Review `orlib/simplex.py`: where could floating-point tolerance cause a wrong pivot?" |
| Explainer | "Explain this sensitivity report to a restaurant owner in 5 sentences." |

## A verification checklist
1. Every number came from code you ran (`orlib`, PuLP, SciPy) — not from the chat.
2. The formulation has units in every constraint.
3. You solved a tiny version by hand and the code agrees.
4. You know which assumptions the model made, and you agree with them.

## Using the Claude API from Python
See Module 14. Minimal example:

```python
import anthropic

client = anthropic.Anthropic()          # credentials from `ant auth login` or ANTHROPIC_API_KEY
msg = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=16000,
    messages=[{"role": "user", "content": "Explain the minimum-ratio test in the simplex method."}],
)
print("".join(b.text for b in msg.content if b.type == "text"))
```
