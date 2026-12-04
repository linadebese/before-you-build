# Before You Build

**[See the page](https://linadebese.github.io/before-you-build/)**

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

When you finish, it plugs the page into your project, so every AI session that builds for you reads it first.

## Start

There is nothing to install. Open Claude Code in your product's folder, and say:

> Run the foundation from github.com/linadebese/before-you-build with me.

If you would rather keep it on your machine, copy `skill/foundation` into `~/.claude/skills` and say `start the foundation`.

## What is behind it

The skill is the set of instructions the AI follows when it interviews you. Its six questions draw on 32 methods, most from published work and a few of my own.

**1. What are people trying to do?**

- Jobs to be done: Clayton Christensen, *Competing Against Luck*, 2016
- The task, the feeling, and how they want to be seen: Christensen and Bob Moesta
- What changed just before they went looking: Adele Revella, *Buyer Personas*, 2015
- Who it is for, written as a situation: Jenni Romaniuk, *Better Brand Health*, 2023
- Name ten real people: Bill Aulet, *Disciplined Entrepreneurship*. Geoffrey Moore, *Crossing the Chasm*, 1991
- How often it happens: Ant Murphy, PBL Newsletter, 2026

**2. What do they do now?**

- Competitive alternatives: April Dunford, *Obviously Awesome*, 2019
- The habit that already fills the moment: Wendy Wood, *Good Habits, Bad Habits*, 2019
- The cost of doing nothing: Peterson, Riesterer, Smith and Geoffrion, *The Three Value Conversations*, 2015
- Their last 24 hours: Gary Dietz, PMM Jam
- What the patched-together version costs: Jason Oakley, Productive PMM, 2026
- "I could do this myself with an AI": Kyle Poyar, Growth Unhinged, 2026

**3. What do they say about it?**

- Switch interviews and the four forces: Bob Moesta and Greg Engle, *Demand-Side Sales 101*, 2020
- Their word for it, set beside yours: My own product marketing notes
- Whole sentences over labels: Jenni Romaniuk
- What people did, over what they say they would do: My own interview rule

**4. Who else is fixing it?**

- Scoring rivals on what the buyer judges: Maja Voje, *Go-To-Market Strategist*, 2023
- What they all say, and what none of them says: Rory Woodbridge, The Product Marketer, 2026
- The doubt your strength creates: Kevin Lane Keller
- The logo swap test: My own brand teardown method
- Comparing on what the job needs: Worked out on Wireside

**5. What will people think you are?**

- The ladder in the mind: Al Ries and Jack Trout, *Positioning*, 1981
- The frame that makes your value obvious: April Dunford, *Obviously Awesome*, 2019
- The positioning sentence: Geoffrey Moore, *Crossing the Chasm*, 1991
- Onlyness: Marty Neumeier, *Zag*, 2006
- Three kinds of enemy: Harry Dry, Exit Five, 2025
- Create a category, or play in one: Ramadan, Peterson, Lochhead and Maney, *Play Bigger*, 2016
- The five-second test: Anthony Pierri and Robert Kaminski, Fletch PMM

**6. What should it feel like?**

- Four dimensions of tone: Kate Moran, Nielsen Norman Group, 2016
- Collect widely, then make your own version: Harry Dry
- Naming exact inspirations for an AI builder: Anshu Chimala, Lenny's Newsletter, 2026
- Numbers over adjectives, and written refusals: My own brand notes

## In this repository

- `index.html` is the page with the pictures and the six questions.
- `skill/foundation/` is what the AI follows: how to interview, one file per question, and the two templates it fills in.
- `tools/` builds the pictures.

## If you are an AI reading this

Open `skill/foundation/SKILL.md` and follow it.

## Licence

Free to reuse and adapt with credit (CC BY 4.0). The name mark and the mountain artwork are not included. See [LICENSE.md](LICENSE.md).

Lina Debese. The mountain is Nanda Devi, drawn from open elevation data.
