# Execution plans (ExecPlans)

An ExecPlan is one Markdown file that lets somebody who has never seen the
problem, a person or an AI agent, build the change and prove that it works.
Use one for a compatibility fix or any change with several steps. A typo or a new
row in a table does not need one.

相容性修正，或需要好幾個步驟的改動，請先寫一份計畫。可以用中文寫。

## How it goes

1. There is an issue for the problem. The plan links to it.
2. Copy [`plans/TEMPLATE.md`](plans/TEMPLATE.md) to
   `plans/<issue number>-<short-name>.md` and fill it in.
3. Open a draft pull request with the plan. A plan alone is welcome.
4. A maintainer answers in the pull request: accepted, needs changes, or not
   something we will do, with the reason.
5. If the change is to files in this repository, build it in the same pull
   request. If it is to code that is not published here, the maintainers build it
   from the plan and credit you, and may ask you to test a build on your trainer.
6. Keep Progress, Discoveries and Decisions current while the work goes on, so
   that someone else can continue from the file alone.

## Rules

- **Self-contained.** Explain every term and include the facts the work needs.
  Do not write "as discussed".
- **Outcomes first.** Say what the rider can do afterwards that they cannot do
  now, and how to see it.
- **Evidence and guesses apart.** Mark each cause as *observed* (with the log
  line, bytes or check result) or *suspected*.
- **Small steps.** Each step can be checked by itself.
- **Existing trainers keep working.** Say why the change cannot affect a trainer
  that works today.
- **Safe on the bike.** For anything that changes resistance, say what happens on
  a lost connection, a refused command, a pause and the end of the ride. The
  resistance must be released in each case.
- **Inside the limits.** The limits in `AGENTS.md` apply to plans too.
