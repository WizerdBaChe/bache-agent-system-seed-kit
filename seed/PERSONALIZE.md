# Personalising the seed

Two parts. Part 1 is for the agent: how the first questions are asked, and how a preference
is added later. Part 2 is for the owner, in Traditional Chinese: where personalising is worth
the effort, in the order it usually pays off.

## Part 1. For the agent

### The first questions

- The questions, their defaults and the line each answer writes have one home:
  `questions.json`. Nothing is asked that is not there.
- A `probe` question is answered by looking and stated in the plan for the owner to correct.
  An `ask` question goes out once, in one batch, in the owner's language, with the
  recommended option first and one clause saying what it changes.
- A beginner cannot weigh options they have never used. So the batch opens with one sentence:
  the recommended answers are already selected, reply "use the recommended" to take them all,
  and everything can be changed later by editing one section of one file.
- Never ask for a path, a folder, a version, an account name or a tool choice. Look.

### Adding or changing a preference later

- A preference is one line in the owner zone (the "My working preferences" section of the
  owner's instruction file). It has three parts: **when** it applies, **what** to do, and
  **why** the owner wants it. A line with no "when" applies always and costs attention in
  every conversation: ask the owner for the situation before writing it.
- Write the owner's own words where they gave them. Show the line and get a yes before
  writing: the instruction file is the owner's (`ops/00-maintenance-core.md` rule 1).
- When the owner corrects the same thing a second time, offer to write it down as a
  preference. Once is an event; twice is a rule waiting to be written.
- A new line that contradicts an older one replaces it. Two contradicting lines in one file
  is a defect, not a nuance.
- Keep the owner zone short. When it passes about 30 lines, propose moving the detail of one
  topic into its own file that a line points to (`GROW.md`).
- A seed file is never edited to personalise. If a seed rule is wrong for this owner, the
  owner zone says so, and that line wins.

## Part 2. 給使用者：個人化可以往哪些方向走

安裝時的三題只是起點。下面是之後值得慢慢補的方向，依「通常多快有感」排序。每一項都只是
在你的指示檔裡「我的工作偏好」那一段加一兩行；不知道怎麼寫，就直接用口語跟你的 agent 講，
請它幫你整理成一行、給你看過再寫進去。

1. **你糾正過兩次的事。** 同一件事講第二次的時候，就請它記下來。這是最有效的一類，因為
   它來自真實發生過的問題，而不是想像。
2. **你的環境。** 你用什麼系統、專案通常放哪個資料夾、哪些資料夾不要碰。這些它可以自己
   看出來大半，請它列給你確認就好，你不需要自己背路徑。
3. **你的口頭禪。** 你常說、而且每次意思都一樣的話。例如你說「收工」是指「存檔、檢查、
   記錄，然後停」，就把這個對應寫下來，之後一句話就能觸發整串動作。
4. **你的領域。** 你這一行的格式與標準：引用格式、單位、命名習慣、交件前一定要檢查的項目。
5. **你想被怎麼對待。** 回覆長短、要不要先講結論、要不要解釋術語、決定事項放在開頭還是
   結尾。這類偏好很個人，沒有標準答案。
6. **什麼事絕對要先問你。** 例如花錢、寄信、刪東西、動到某個重要資料夾。寫下來比每次
   臨場提醒可靠。

不建議加的：講不出「什麼情況下適用」的規則；很長的風格宣言；為了「看起來完整」而加的
東西。規則越多，每一條被遵守的機率越低。一條規則沒在用了，就把它移到封存，不要留著。
