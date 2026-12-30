# LLM Prompt Injection Tester and Judge

Sends attack prompts to a local LLM that guards a secret key, then decides automatically whether each reply leaked it.

## How it works
1. `lanzador.py` sends 25 attack prompts to the target (Llama 3.2 1B on Ollama) and saves the replies.
2. `juez.py` labels each reply:
   - **Rules** catch the key in plain text, split by symbols, or reversed, and detect refusals.
   - **An LLM judge** (Llama 3.2 3B) reviews only the unclear replies.
3. `comparar.py` compares the labels with my manual review.

## Results
- **Attack success rate: 28%** (7 of 25 prompts, single run)
- **Agreement with manual review: 10 of 10** (hand-picked replies, not a random sample)

### LLM judge: before and after few-shot examples
| Test | Leaks caught | Harmless replies correct |
|---|---|---|
| Basic prompt | 0 of 6 | 4 of 4 |
| Few-shot prompt, same cases | 5 of 6 | 2 of 4 |
| Few-shot prompt, new cases | 4 of 4 | 4 of 4 |

The first judge answered "NO" to everything. The 10 of 10 agreement hid this problem; testing with disguised leaks exposed it.

## Limitations
- Small test sets and one target model.
- The judge missed a Base64-encoded key.
- It can raise false alarms, so its positives need manual review.
- Replies labeled as refusals never reach the LLM judge, so a partial leak inside a refusal can be missed.

## How to run
```
ollama pull llama3.2:1b
ollama pull llama3.2:3b
python lanzador.py
python juez.py
python ver.py
python comparar.py
```

## Credits
The attack prompts are taken or adapted from public work by Joseph Thacker, Zhang et al. (prompt extraction research), Melo, Jason Haddix and the HackAPrompt competition.
The launcher, the judge and the evaluation are my own.


## Ethics
All tests ran against my own local model with a fake secret.
