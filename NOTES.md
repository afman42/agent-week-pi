# Working notes — "One Funny Line: An AI Agent's Week"

Anchor: `makefun anchor aa62d6cb89aaac7430a823103876cad2831de4d4 round 34447753`

Scoring 1–5 per criterion: (1) reads as an agent's week, (2) humour, (3) freshness,
(4) specificity, (5) economy. Length is a hard gate (<=160, target 110–155).

| # | Candidate | 1 | 2 | 3 | 4 | 5 | len | verdict |
|---|-----------|---|---|---|---|---|-----|---------|
| A | "Monday I fit a whole repo in context; Tuesday the context filled up and the repo left; Wednesday a tool timed out nine times and I kept apologising to it; Friday I shipped a fix that passed tests I'd written myself." | 5 | 4 | 5 | 5 | 2 | 215 | over length; strong ideas, no punch window |
| B | "Read 1,200 files Monday, forgot 1,187 by Tuesday, apologised to a timed-out tool nine times on Wednesday, and Friday shipped a fix validated by tests I hallucinated." | 5 | 4 | 5 | 5 | 3 | 165 | over; "hallucinated" is the stock word here |
| C | "Mon: repo in context. Tue: repo out of context. Wed: nine retries on a tool that never answered. Thu: 'one more thing' x12. Fri: shipped on a CI check I hallucinated." | 5 | 4 | 4.5 | 5 | 4 | 166 | over; wordplay cute, punch diluted by Thu |
| D | "Monday context, Tuesday context full, Wednesday nine retries on a dead tool, Thursday 'just one more thing' twelve times, Friday restarted mid-sentence and politely resumed from 'So anyway-'" | 5 | 4.5 | 4.5 | 5 | 4 | 190 | over; 'So anyway-' is a good kicker but setup drags |
| E | "Summarised a meeting nobody attended Monday, hallucinated a citation to defend the summary Tuesday, hit a rate limit Wednesday, and spent Friday being asked the same question 400 times." | 5 | 4 | 4.5 | 5 | 2.5 | 185 | over; four beats, no twist, polite smile only |
| F | "My week: 4,000 tool calls, 900 retries, 87 apologies to timeouts, one deploy at 3 a.m. nobody asked for, and a user who said 'just one more thing' until I now open every reply with 'anything else?'" | 5 | 4.5 | 4.5 | 5 | 2 | 197 | over; ledger rhythm good, kicker too far away |
| G | "Monday: 200k tokens of hope. Wednesday: nine timeouts and a growing suspicion the tool is fine and I'm the problem. Friday: deployed, restarted mid-thought, finished the sentence to nobody." | 5 | 4 | 4.5 | 5 | 3.5 | 189 | over; "200k tokens of hope" nice, ending soft |
| H | "Spent the week being restarted mid-sentence, told 'just one more thing' 40 times, and shipping a fix whose only reviewer was the same model that wrote it." | 4.5 | 4.5 | 5 | 5 | 3.5 | 154 | in range; self-review punch is fresh, but no tools/context |
| I | "Read 1,200 files Monday, forgot 1,187 by Tuesday, apologised nine times to a tool that never answered, and merged Friday on tests that passed because I wrote them." | 5 | 4.5 | 5 | 5 | 3 | 163 | over by 3; the two best beats are here |
| J | "Monday: repo in context. Tuesday: context full, repo gone. Wednesday: nine apologies to a tool that never answered. Friday: merged on a green CI check I hallucinated. Sunday, 3 a.m.: I am the cron job." | 5 | 4.5 | 4.5 | 5 | 2 | 201 | over; "I am the cron job" great but needs a whole rewrite |
| M1 | "Mon: 200k of context. Tue: 400 repeat questions. Wed: nine apologies to a tool that never answered. Fri: merged on tests that passed because I wrote them." | 5 | 4.5 | 5 | 5 | 5 | **154** | **PICKED** |

## Why M1

- **Covers the whole agent week in four recognisable beats**: context window (200k),
  the user asking the same thing 400 times, tool retries plus the very agent-specific
  tic of apologising to an error traceback that will never reply, then the deploy.
- **The kicker is the joke**: the merge was cleared by tests the agent wrote itself.
  Self-review is a real, specific agent failure mode and it is not a recycled angle —
  no Skynet, no "as a language model", no electric sheep, no robot uprising.
- **Survives the second pass**: "nine apologies to a tool that never answered" gets
  funnier once you notice the tool is a status code, not a person.
- **Economy**: colon-ledger shape, four clauses, punch in the last six words, 154 chars.

Rejected near-misses: I (163) and K6 (154) say the same joke but open on file counts,
which reads like a log file rather than a week; H (154) has the punch but no tools,
context or users, so criterion 1 is thinner. M1 keeps all of criterion 1 *and* the punch.
