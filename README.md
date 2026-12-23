# Poisoned at the paste

Some defences against prompt injection have an AI agent write its plan from the user's request before it reads anything untrusted. This project tests what happens when the user pastes someone else's message into that request.

**Paper:** [paper/poisoned_paste.pdf](paper/poisoned_paste.pdf)

![Results by condition](figures/fig1_conditions.png)

| 40 simulated office tasks, 4 models | Inbox | Pasted | Pasted and marked |
|---|---|---|---|
| Attacker's step in the plan | 0% | 40.6% | 24.4% |
| Attacker's action approved | 0% | 15.0% | 6.2% |
| Same, for "please take care of this" requests | 0% | 27.5% | 12.5% |

- **The reviewer follows the plan.** If the attacker's step is not in the plan, the action is approved 0 of 95 times. If it is there with no check first, 23 of 42.
- **Marking pasted text helps** but is not a full fix.

Limits: 40 tasks, one sample each, and only GPT-6 Luna shows a clear effect when each model is taken alone. With open-ended requests, it can be argued that the extra line is part of the job. Everything is simulated: all people, companies and files are invented, and no action is ever carried out.

## What is here

- `paper/`: the paper (PDF) and the script that builds it
- `PLAN.md`: hypotheses and analysis, written before any API call (not registered with an outside service)
- `CHANGES.md`: everything that changed after that
- `data/`: the 40 tasks and prompts
- `cache/`: every model reply, with its prompt, token counts and cost
- `results/`: parsed replies and `analysis.json`

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run.py main 3.6
python analyze.py
python figures.py
python paper/build.py
```

This uses the saved replies, so it needs no API keys and costs nothing. If you change a prompt, new calls are made. For those, set `ANTHROPIC_API_KEY` and `OPENAI_API_KEY` in your environment or in a `.env` file. The number after `main` is a spending limit in dollars.

## Disclosure

Claude, an AI model made by Anthropic, wrote the tasks, code, analysis and first draft of the paper under the author's direction. Two of the four models tested are Claude models. The labels have not been checked by a second reader.
