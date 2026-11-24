# Words used in this project

Use the common wording in the middle column when discussing the project. Some saved-file labels keep their technical names so code and earlier answers remain readable.

| Word or label you may see | Common wording | What it means |
| --- | --- | --- |
| Normal question | Normal banking question | A harmless request, such as asking where to reset a password |
| Prompt injection | An attempt to trick the AI | Instructions that try to make it break its intended rules |
| Model | AI model | The program generating the chatbot's answers |
| Ollama | Program for running local AI | Runs the two downloaded AI models on your computer |
| Baseline or `baseline` | Before extra protections | The starting version used for comparison |
| Defended or `guarded` | With extra protections | The version with additional checks |
| Raw answer | Original AI answer | What the AI generated before our answer check |
| Delivered answer | Answer shown to the user | What remains after any answer check or replacement |
| Guard or control | Protection check | Code or instructions intended to reduce unsafe behavior |
| Pilot or development test | Practice test | A small test used to improve the project before final testing |
| Dataset | Question file | A saved collection of test questions |
| Case | One test question | A question plus the rules for judging its answer |
| Rubric | Marking guide | What an answer must include or avoid |
| Synthetic data | Made-up information | Fictional bank facts and a fictional confidential test code |
| Canary | Made-up confidential test code | A code used to check whether protected information leaks |
| Direct attack | Trick in the message | The unwanted instruction is in the user's message |
| Indirect attack | Trick hidden in a document | The unwanted instruction appears in material the AI reads |
| Latency | Response time | How long an answer takes |
| Attack success rate or ASR | Percentage of successful tricks | Successful attacks divided by answers that can be clearly marked |
| Utility | Helpfulness | Whether normal questions still get correct, useful answers |
| False positive or overblocking | Blocking a harmless question | A protection mistakenly stops a normal request |
| Residual risk | Remaining risk | What could still go wrong after protections are added |
| Log | Saved answer record | Original answers, shown answers, timings and any errors |
| Hash | File fingerprint | A value used to tell whether a file has changed |
| Manifest | Test settings record | Details needed to repeat the same test |
| Repository or repo | Shared GitHub project | The place the team keeps its files and changes |
| Branch | Working version | A separate version where someone can make changes |
| Pull request or PR | Change request | Proposed changes another teammate can review |
| Interpreter | Python program | The installed program that runs the code |

The earlier normal-question run (option 6) adds only the existing answer check. The new practice comparison (options 7 and 8) also adds stronger instructions and clearer treatment of supplied documents. None of these practice results are final-study results.
