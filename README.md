# give-code-face

**Nana Kwame T. Nimako** · ID: 6654 · Cohort A

I chose the **grade checker**. It's my Python program that takes your quiz, midterm and final scores for Law, Calculus and CS, works out a weighted score per course, gives you a letter grade and a pass/fail, then spits out a weighted average and a GPA at the end. This repo is that same program, but with a face on it.

**Live page:** https://profbook.github.io/grade-checker/

![Flowchart of main.py](plan.png)

## What's in here

| File | What it is |
|---|---|
| `main.py` | The original. Comments and all. Sorry not sorry |
| `index.html` | The web version. Same Python, running in the browser through PyScript |
| `plan.png` | Flowchart of `main.py`, based on the code and my comments |
| `screenshots/` | Three screenshots of the live page doing its thing |
| `AI_USE.md` | Which AI I used and the prompts I gave it |

## How to run main.py

You need Python 3. Nothing to install.

```sh
python3 main.py
```

Then type a course name (`Law`, `Calculus` or `CS`), your quiz scores separated by spaces, then your midterm and final. Le loop de loop keeps going until all three courses have a score, then you get your weighted average and GPA.

To run the web version locally, just open `index.html` in a browser (needs internet the first time so PyScript can load). Or use the link above.

## Test inputs and outputs

I ran the same inputs through `python3 main.py` and through the live page. Tests 1 to 3 were one run, entered in that order.

| # | Inputs | Output (Python) | Web page matched? |
|---|---|---|---|
| 1 | `Law` → `80 90` → `70` → `85` | Your final score for Law is: 80.50 · grade is an A · passed | ✅ |
| 2 | `Calculus` → `60 70 80` → `65` → `55` | Your final score for Calculus is: 62.25 · grade is a C · passed | ✅ |
| 3 | `CS` → `50` → `40` → `45` | Your final score for CS is: 45.00 · below a C · failed. Then weighted average 60.95, GPA 2.0 | ✅ |
| 4 | `Biology` | Invalid course name entered. Please enter either Law, Calculus, or CS. (asks again) | ✅ |
| 5 | `Law` → `90 105` | Invalid score entered. Please enter scores between 0 and 100. (program stops) | ✅ |

Screenshots: [full run](screenshots/01-full-run.png) · [bad course name and empty scores](screenshots/02-invalid-course-and-empty-scores.png) · [score over 100](screenshots/03-invalid-score.png)

## Reflection

**1. Which parts of my Python code can I still recognise in the app, and which disappeared or changed?**

Honestly, most of it. The whole thing is still my code, giant if statement and all. All three weightings (Law 20/30/50, Calculus 25/35/40, CS 30/30/40), the 0 to 100 checks, the exact course names it accepts, the `count > 0` check, my manual total/count average loop (still didn't use `statistics`, still too far gone), the grade bands, pass at 60, the credit-hour average over 11 and the GPA bands are all in there, word for word.

What changed is the plumbing. Every `input()` became a `yield` so the page can hand the program your answer, `exit()` became `return`, and `print()` now makes a chat bubble instead of a line in the terminal. My comments didn't make it into the web version (rip). The prompt and your answer are now two separate bubbles instead of sitting on one line. If you type something that isn't a number, Python would throw a whole traceback at you, and the page shows a one-line `ValueError` instead.

**2. Did the app ever give a different answer from my Python? What caused it, and how did I find out?**

No, not in anything I tested. I had the AI run the same five inputs through `python3 main.py` on my laptop and through the live page (its browser agent typed the inputs in and read every bubble back), and every score, grade and message matched exactly. It also tested the program logic on its own before putting it on the page. The only differences are presentation stuff: the page says "Program ended. Reload the page to run it again." where Python would just quit, and the shorter crash message I mentioned above. One thing that looked like a difference but wasn't: when I fed the Python inputs from a file, it crashed with `EOFError` at the end. That was just the inputs running out, not the program.

**3. What did the AI add that I didn't ask for? Was any of it wrong or unnecessary?**

I said no new features, and it mostly stuck to that, but the design pass added a lot of extras: green and red colouring on the messages, a loading spinner, a graduation-cap header saying "Law · Calculus · CS", dark mode, the Inter font from Google Fonts, an "(empty)" bubble when you submit nothing, and the "Program ended" line. It also made a GitHub repo and turned on GitHub Pages when I asked for a link.

Unnecessary: the colours work by checking how each message *starts* (like "Congratulations" or "Unfortunately"), so if I ever reword a message, the colour could go wrong. The font and dark mode are nice but nobody asked. Slightly wrong: when the program ends, the last thing you typed stays greyed out in the text box (you can see "45" and "90 105" in the screenshots). It doesn't affect any results, it just looks a bit off.

**4. Who could actually use this app, and what would I need to change before giving it to them?**

Realistically, students taking exactly these three courses with exactly these weightings and credit hours, so me and people in my cohort. Before I gave it to them I'd want to:

- Check the weightings, grade bands and GPA cut-offs against the actual course outlines, because right now they're whatever I typed.
- Stop the whole thing ending on one typo. A score of 105 or a stray letter means reloading and starting over, which would get annoying fast.
- Accept course names like "LAW" or " Law" with a space, not just my exact spellings.
- Say clearly that it's an estimate, not an official grade.
- Maybe let people change the courses and weightings themselves, because otherwise anyone outside my exact situation can't use it. (I don't want to think about 5 courses though.)
