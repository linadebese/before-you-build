# Before You Build

Build for everybody and you end up building for nobody.

Building a product has to be intentional, or you end up with a sloppy one. This is the foundation to lay before you start investing in building anything. You come in with only an idea, and you leave with your ICP, your jobs to be done, your competitors and your positioning, on one page.

![A route up a mountain with six camps, one for each question, and a flag at the top marked ready to build.](assets/before-you-build-1080x1350.png)

## What you leave with

![A wheel with an idea in the middle, six questions around it, and what each one leaves you with on the outside.](assets/wheel.png)

| | The question | You get |
|---|---|---|
| 1 | What are people trying to do? | Jobs to be done, and a first cut of your ICP |
| 2 | What do they do now? | Your real alternatives, including doing nothing |
| 3 | What do they say about it? | Your customers' own words, counted by person |
| 4 | Who else is fixing it? | Your competitors, and the gap they leave |
| 5 | What will people think you are? | Your positioning |
| 6 | What should it feel like? | Your inspirations |

## How it goes

An AI interviews you, and you answer by talking. There are three sittings of about 30 minutes. In the first you talk. Then the AI goes off and reads reviews, forums and about ten products like yours. In the second you react to what it found. In the third you decide, and it finishes your page.

You can stop whenever you like. It remembers where you were, and anything you skipped comes back next time.

## Start

There is nothing to install. Open Claude Code in your product's folder, and say:

> Run the foundation from github.com/linadebese/before-you-build with me.

If you would rather keep it on your machine, copy `skill/foundation` into `~/.claude/skills` and say `start the foundation`.

## What is behind it

The skill is a set of instructions the AI follows to interview you. It asks one question at a time, keeps your own words, does the reading between sittings and writes your page. Each question stands on someone's published work.

| | The method | Where it comes from |
|---|---|---|
| 1 | Jobs to be done | Clayton Christensen, *Competing Against Luck*, 2016 |
| 2 | Competitive alternatives | April Dunford, *Obviously Awesome*, 2019 |
| 3 | Switch interviews and the four forces | Bob Moesta, *Demand-Side Sales 101*, 2020 |
| 4 | A scan of about ten products, compared on what the job needs | Worked out while building Wireside |
| 5 | Positioning and category | Al Ries and Jack Trout, *Positioning*, 1981. April Dunford. Lochhead, Ramadan and Maney, *Play Bigger*, 2016 |
| 6 | Named inspirations | Brand practice, and Anshu Chimala in Lenny's Newsletter, 2026 |

It was worked out on one product, Wireside, an app that emails you when an event in your city fits your taste, and the examples were checked against that project's records. No other team has run it yet, so the 90 minutes is a plan.

## In this repository

- `index.html` is the page with the pictures and the six questions.
- `skill/foundation/` is what the AI follows: how to interview, one file per question, and the two templates it fills in.
- `tools/` builds the pictures.

## If you are an AI reading this

Open `skill/foundation/SKILL.md` and follow it.

## Licence

Free to reuse and adapt with credit (CC BY 4.0). The name mark and the mountain artwork are not included. See [LICENSE.md](LICENSE.md).

Lina Debese. The mountain is Nanda Devi, drawn from open elevation data.
