# coach-lens

An MCP server that lets AI agents review training programs through coaching principles (strength, hypertrophy, nutrition, and lifter (my own personal advice and opinions).

## Demo

Demo Link: https://youtube.com/shorts/6PDa-uJqw3o?feature=share  

Example of synthesis:

<img width="754" height="758" alt="Screenshot 2026-12-13 at 10 10 41 PM" src="https://github.com/user-attachments/assets/23b8ae2d-871a-4c88-a974-0fb888a380ed" />

<img width="744" height="737" alt="Screenshot 2026-12-13 at 10 10 53 PM" src="https://github.com/user-attachments/assets/bcb58766-d8e8-4a86-879e-ff9d3ad353a8" />


## Why

I created this because when you try to get fitness advice, it’s very generic and not thoroughly evaluated. A program should be judged against specific principles: which ones it follows, which ones it breaks, and what to fix. This way, each program is judged against the same principles, and you can check the advice against the sources (which are provided below).

## How it works

```
you -> host (ex. Claude Code) -> coach-lens server -> coaches/*.json
       writes the review      <-  returns a brief
```

1. You give the host (agent) a training program and ask for a review. You can choose only one coach to evaluate it, or all of them. 
2. The agent calls `consult_coach` once per coach. The calls don't depend on each other, so they can run in parallel.
3. For each call, the server reads that coach's profile and returns a brief: the coach's principles, questions, red flags, output instructions, and your program.
4. The agent writes a review from each brief. You might get separate reviews or one combined review, so say which one you want in your prompt. 

| Tool | What it does |
|---|---|
| `list_coaches` | Lists each coach's id, name, and lens |
| `get_coach` | Returns one coach's full profile |
| `consult_coach` | Returns a brief for reviewing a program through one coach's lens |
| `record_feedback` | Saves your 1-5 rating of a review, with an optional note |

| Coach id | Based on |
|---|---|
| `strength` | Mark Rippetoe's writing on novice linear progression |
| `hypertrophy` | Research by Brad Schoenfeld and co-authors on weekly training volume |
| `nutrition` | The ISSN position stand on protein and exercise |
| `lifter` | My own experience from one year of lifting as a student |

## Quickstart

You need Python 3.13 or later, [uv](https://docs.astral.sh/uv/), and [Claude Code](https://claude.com/claude-code).

```bash
git clone https://github.com/pearllllllll/coach-lens.git
cd coach-lens
uv sync
claude mcp add coach-lens -- uv --directory "$(pwd)" run server.py
```

Start Claude Code in the same folder (by typing 'claude' in the terminal) and try this prompt:

> Ues the coach-lens MCP tools, evaluate examples/program.md with the strength, hypertrophy, nutrition, and lifter coaches. Tell me where they agree, where they disagree, and what to change first.

To add a coach, put another JSON file in `coaches/` with the same fields as the existing ones. No code changes are needed.

## Design decisions

- **Coaches are data, not code.** Each coach is a JSON file, so people who don't write code, including the coaches themselves, can edit one. A principle is what the coach believes, a question is how they check it, and a red flag is a sign that it is being broken.
- **The server returns a brief, and the agent does the reasoning.** The server never calls an LLM. The host already is one, and adding a second would make the system hard to follow and debug.
- **Errors tell the model what to do next.** Tools raise `ToolError` with a message the model can act on. For example, an unknown coach id returns the list of valid ids.
- **Feedback is stored as JSONL.** Each rating is one line added to `feedback.jsonl`, so saving one never rewrites earlier ones. The file stays on your machine and is ignored by git. 

## Results

I wrote a sample program, [examples/program.md](examples/program.md), with 8 planted flaws (full list can be found in NOTES.md), such as the same weights every week, no rest days, and 45 g of protein a day. Then I compared the three-coach panel (strength, hypertrophy, nutrition) with a plain prompt that didn't use the server.

| Run | Flaws caught |
|---|---|
| Panel, run 1 | 7 of 8 (didn't catch the missed sessions flaw) |
| Panel, run 2 | 8 of 8 |
| Plain prompt | 8 of 8 |

The panel did not catch more flaws than the plain prompt. What it added was identifying the source: each proposed change was tied to the coaches who supported it. Because of the miss in run 1, I added a question about consistency to the strength profile.

I also tested the `lifter` coach alone on a second program, [examples/student_program.md](examples/student_program.md), with 11 planted flaws. It caught all 11. I didn't run a plain prompt on that one.

These are a few runs on programs I wrote and scored myself, so they are a basic check.

## Limitations and next steps

- The strength, hypertrophy, and nutrition profiles are inspired by published work. The people and organizations behind that work have not reviewed or endorsed them.
- Reviews are general education, not medical advice.
- Profiles are not versioned yet, so a rating doesn't record which version of a profile it was for.
- Feedback is saved but not yet used to improve the profiles.
- Since a plain prompt caught about the same flaws as a prompt with the server, the next steps would be to add actual coach interviews and create profiles based on that. This way there is information that can be referenced that normal Claude does not already have or can access. 

## Credits

- Mark Rippetoe, [The Novice Effect](https://startingstrength.com/contentfiles/novice_effect_rippetoe.pdf)
- Brad Schoenfeld et al., [Dose-response relationship between weekly resistance training volume and increases in muscle mass: a systematic review and meta-analysis](https://www.researchgate.net/profile/Brad-Schoenfeld/publication/305455324_Dose-response_relationship_between_weekly_resistance_training_volume_and_increases_in_muscle_mass_A_systematic_review_and_meta-analysis/links/59dc0269458515e9ab4527d6/Dose-response-relationship-between-weekly-resistance-training-volume-and-increases-in-muscle-mass-A-systematic-review-and-meta-analysis.pdf)
- International Society of Sports Nutrition, [Position stand: protein and exercise](https://pmc.ncbi.nlm.nih.gov/articles/PMC5477153/)
