# Contributing / 參與

Thank you for helping. You do not need to be a programmer: a clear problem
report, or one line saying that your trainer works, helps every rider.
謝謝您幫忙。不會寫程式也可以參與：一份清楚的問題回報，或告訴我們您的訓練台可以用，對每位騎士都有幫助。

## If you use an AI agent / 如果您有 AI 代理人

Open this repository with Codex, Claude Code, Gemini CLI or another agent. It
reads `AGENTS.md` and knows our workflow. You can say, for example:
用 Codex、Claude Code、Gemini CLI 或其他代理人打開這個 repo，它會讀 `AGENTS.md`，照我們的流程做。您可以這樣說：

- "The Bridge cannot find my trainer. Help me find out why."
  「Bridge 找不到我的訓練台，幫我找原因。」
- "Turn this problem into an issue and show it to me first."
  「把這個問題寫成 issue，先給我看過。」
- "My trainer has no resistance. Check it and write a plan for a fix."
  「我的訓練台沒有阻力，檢查一下，寫一份修正計畫。」

Issues are public. The agent must show you the full text and wait for your yes.
Issue 是公開的。代理人必須先給您看完整內容，等您同意才能送出。

## Ways to help / 可以怎麼幫

| You have / 您有 | Do this / 請這樣做 |
| --- | --- |
| A problem / 遇到問題 | New issue: **Problem report / 問題回報** |
| A trainer, working or not / 一台訓練台，能不能用都可以 | New issue: **Trainer compatibility / 訓練台相容性** |
| A question or an idea / 問題或想法 | New issue: **Question or idea / 提問或建議** |
| A better text or a tested trainer / 更好的文字，或測過的訓練台 | Pull request |
| A fix for a trainer / 訓練台的修正 | An issue, then a plan as in [`PLANS.md`](PLANS.md), then a pull request |

## Pull requests

1. Fork the repository and make a branch. One subject per pull request.
2. Fill in the template. Say what you tested and what you did not.
3. If an AI agent wrote part of it, say so. You are responsible for what you send,
   so read it first.
4. A maintainer reviews every pull request. Nothing is merged automatically.

The Bridge is built from a repository that is not public yet. When we accept a
change to the program, we build it there, and it reaches you in the next
release, with credit to you in the changelog.

Do not include game files, route files, decompiled code, game memory addresses,
or anyone's personal data. Contributions to this repository are accepted under the
Apache License 2.0; changes to the route reader are under GPL-3.0-or-later.
請不要附上遊戲檔案、路線檔、反編譯的程式碼、遊戲記憶體位址，或任何人的個人資料。
