# AI skills for backend developers

A $40 order has two shipping updates. A report adds them up and shows $80. What would you ask an AI assistant to check first?

I use small examples like this to test the advice I get. Each folder has instructions for an agent, a question you can copy, and a local check you can run without an AI account. All data is made up.

## Try the $40 example

1. Open [the SQL skill](skills/check-sql-joins/SKILL.md). Give your assistant the instructions and the sample question. Ask it to predict the result before you show it the answer.
2. From the project root, run `python3 skills/check-sql-joins/check.py` with Python 3.10 or later. No extra packages or database server are needed.
3. Look for `Join $80, EXISTS $40`. Add another order for the same price. Can your fix still count two different orders?

## Pick a task

| Task | Question to try |
| --- | --- |
| [Code review](skills/review-retries/SKILL.md) | Save trade T7 for $80. Retry it at $80, then at $81. What could the early return hide? |
| [SQL performance](skills/check-sql-joins/SKILL.md) | Only include orders with an update. One $40 order has two updates. Why does SUM show $80? |
| [API design](skills/review-api-pages/SKILL.md) | Rows (10,1), (10,2), (11,3) are sorted by time then ID. Page size is one. What does time > 10 miss? |
| [Test generation](skills/write-boundary-tests/SKILL.md) | Day one spans seconds 0 to 86400. Where should a trade at 86400 go? |
| [Documentation](skills/document-results/SKILL.md) | Two sources each return 0. The third times out. What should the help text say? |
| [Pull request preparation](skills/draft-pull-request/SKILL.md) | A report had 50 trades. Sixteen had no account name. The new lookup returns 34 rows. Write a review note. |
| [Debugging](skills/debug-timeline/SKILL.md) | On the same UTC day latency rose at 9:50 AM. The release was at 10 AM. The alert came at 10:05 AM. Did the release start it? |

## Use a skill with your agent

Read the folder first. Copy one complete skill folder into the skills directory your coding tool supports, or paste its instructions into a chat. Start with one task. If the answer misses a case, add a small example and try it again. Keep your review and tests in the loop.

## Check all seven examples

Run `python3 verify.py`. It checks each skill's name and links and runs its example locally. The examples test the underlying behavior. They cannot guarantee an agent will get the answer right.

[More backend examples](https://github.com/cploutarchou/backend-engineering-examples) · [Christos Ploutarchou](https://christosploutarchou.com/)
