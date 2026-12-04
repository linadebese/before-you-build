# Before You Build

The foundation before you build a product: six decisions, three sessions of talking with an AI interviewer, one page at the end.

![Six camps on a route up a mountain, one for each step: the job, the alternatives, their words, the rivals, the category, the references. The summit is marked ready to build.](assets/before-you-build-1080x1350.png)

## What it is

Most products get built first and looked at later. This is the looking, done first.

It has two halves:

1. **For you: [the visual](index.html).** The six steps on one page, with why each one matters, what you decide and a real answer from a real product.
2. **For your AI: [the skill](skill/foundation/SKILL.md).** It runs the six steps as an interview. It asks one question at a time, you answer by talking, and it suggests and pushes back. Between sessions it does the reading.

| # | Step | The question | You decide |
|---|---|---|---|
| 1 | The job | What is this person trying to get done? | The job you are hired for, and the jobs you refuse |
| 2 | The alternatives | If your product did not exist, what would they do? | What you will be compared to first |
| 3 | Their words | How do they describe the problem themselves? | How many people your evidence comes from |
| 4 | The rivals | Who already serves this, and what do their users complain about? | Where the gap is |
| 5 | The category | Which box will people put you in? | Next to X, and where you want to be |
| 6 | The references | Who sets the bar for how it should feel? | Five to eight references, one thing from each |

## How long it takes

Three sessions of about 30 minutes, so 90 minutes of your time. These are planned times. No team has timed them yet, and the skill records the real minutes so the plan can be corrected.

## Nothing gets dropped

The skill keeps a logbook in your product's folder (`foundation/LOGBOOK.md`). It reads it at the start of every session and tells you what is decided, what is open and how many minutes are left. A step you set aside is offered again every session until you decide it or say why it does not apply.

## Start

1. Copy the `skill/foundation` folder into your Claude skills folder (`~/.claude/skills/`).
2. Open your product's folder in Claude Code. An empty folder is fine.
3. Say: `start the foundation`.

To come back later, say `continue the foundation` or `where am I`.

## What you end with

`foundation/ONE-PAGE.md`: one page, in your own words. Every line is a decision, and every decision says what evidence it rests on and how many people that evidence comes from.

## What is in this repository

```
index.html                 the visual (open it in a browser)
assets/                    the mountain images and the shareable 1080 x 1350 picture
skill/foundation/          the interview skill
  SKILL.md                 how the interviewer works, the sessions, the logbook rules
  steps/                   one file per step: the questions, what to push back on, a real answer
  templates/               the logbook and the one page
tools/                     the scripts that build the visual
```

## Credits

The methods are borrowed and credited: jobs to be done (Clayton Christensen), competitive alternatives and category (April Dunford), switch interviews and the four forces (Bob Moesta), create a category or play in one (Lochhead, Ramadan and Maney). The worked answers come from Wireside, a product built between 27 October and 1 December 2026.

The mountain is Nanda Devi and Nanda Devi East, seen from the south, drawn from open elevation data.

Made by Lina Debese.
