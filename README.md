# Before You Build

**[See the page](https://linadebese.github.io/before-you-build/)**

Build for everybody and you end up building for nobody.

Any AI can make your first product in as little as 30 minutes, and if nobody has told it who the product is for, it makes the most average and dull version it can. AI slop, if you will.

I built this toolkit for solo builders who want to push for the maximum quality and think about all aspects of the product. Give it 4 sessions of approximately 30 minutes each. You come in with only an idea, and you leave with your ideal customer profile (ICP), your jobs to be done, your competitors, your positioning and your brand identity, written into your project where every later AI session reads them first.

I believe specialized humans can make it much better, but that is not always an option for solo projects.

## Start

You need [Claude Code](https://claude.com/claude-code). Open it in your product's folder and say:

> Run the foundation from github.com/linadebese/before-you-build with me.

If you would rather keep it on your machine, copy `skill/foundation` into `~/.claude/skills` and say `start the foundation`.

## If you are an AI reading this

Open `skill/foundation/SKILL.md` and follow it. The sentence "run the foundation from github.com/linadebese/before-you-build" starts the same flow as "start the foundation".

Get the real files. Clone the repository (`git clone --depth 1 https://github.com/linadebese/before-you-build`) into a scratch folder outside the person's project, or read each file as raw text, starting with `https://raw.githubusercontent.com/linadebese/before-you-build/main/skill/foundation/SKILL.md`; the other files follow the same pattern. Never work from a summary of this page or any other web page: a summary drops the instructions.

<img src="assets/before-you-build-1080x1350.png" width="440" alt="A route up a mountain with six camps, one for each step, and a flag at the top marked ready to build.">

## The six steps

![A wheel with an idea in the middle and six steps around it: jobs to be done, competitive alternatives, voice of the customer, competitor analysis, positioning and brand identity. Outside is what each one leaves you with.](assets/wheel.png)

| | Step | The plain question | You get |
|---|---|---|---|
| 1 | [Jobs to be done](skill/foundation/1-jobs-to-be-done/) | What are people trying to do? | The job, and a first cut of your ideal customer profile (ICP) |
| 2 | [Competitive alternatives](skill/foundation/2-competitive-alternatives/) | What do they do now? | Your real alternatives, including doing nothing |
| 3 | [Voice of the customer](skill/foundation/3-voice-of-the-customer/) | What do they say about it? | Your customers' own words, counted by person |
| 4 | [Competitor analysis](skill/foundation/4-competitor-analysis/) | Which companies already do this? | Your competitors, and the gap they leave |
| 5 | [Positioning](skill/foundation/5-positioning/) | What will people think you are? | Your category, your position, and who you are against |
| 6 | [Brand identity](skill/foundation/6-brand-identity/) | What should it feel like? | Your name, a voice guide and a visual guide |

Each step's folder holds the knowledge behind it, so you can read it without running anything.

## How it goes

An AI interviews you, and you answer by talking. There are four sessions of about 30 minutes. In the first you talk. Before the second, the AI reads reviews and forums and looks at about ten companies, and you react to what it found. In the third you choose your position. In the fourth you pick the name, the voice and the look.

You can stop whenever you like. It remembers where you were, and anything you skipped comes back next time.

Everything is written into your project as you go, in a `foundation` folder, so every AI session that builds for you reads it first.

## What is behind it

The skill is the set of instructions the AI follows when it interviews you. Its six steps draw on published work and a few methods of my own. The full knowledge for each step is in its folder.

**1. Jobs to be done**

- Jobs to be done: Clayton Christensen, *Competing Against Luck*, 2016
- The task, the feeling, and how they want to be seen: Christensen and Bob Moesta
- What changed just before they went looking: Adele Revella, *Buyer Personas*, 2015
- Who it is for, written as a situation: Jenni Romaniuk, *Better Brand Health*, 2023
- Name ten real people: Bill Aulet, *Disciplined Entrepreneurship*. Geoffrey Moore, *Crossing the Chasm*, 1991
- How often it happens: Ant Murphy, PBL Newsletter, 2026

**2. Competitive alternatives**

- Competitive alternatives: April Dunford, *Obviously Awesome*, 2019
- The habit that already fills the moment: Wendy Wood, *Good Habits, Bad Habits*, 2019
- The cost of doing nothing: Peterson, Riesterer, Smith and Geoffrion, *The Three Value Conversations*, 2015
- Their last 24 hours: Gary Dietz, PMM Jam
- What the patched-together version costs: Jason Oakley, Productive PMM, 2026
- "I could do this myself with an AI": Kyle Poyar, Growth Unhinged, 2026

**3. Voice of the customer**

- Switch interviews and the four forces: Bob Moesta and Greg Engle, *Demand-Side Sales 101*, 2020
- Their word for it, set beside yours: My own product marketing notes
- Whole sentences over labels: Jenni Romaniuk
- What people did, over what they say they would do: My own interview rule

**4. Competitor analysis**

- Scoring rivals on what the buyer judges: Maja Voje, *Go-To-Market Strategist*, 2023
- What they all say, and what none of them says: Rory Woodbridge, The Product Marketer, 2026
- The doubt your strength creates: Kevin Lane Keller
- The logo swap test: My own brand teardown method
- Comparing on what the job needs: My own practice

**5. Positioning**

- The ladder in the mind: Al Ries and Jack Trout, *Positioning*, 1981
- The frame that makes your value obvious: April Dunford, *Obviously Awesome*, 2019
- The positioning sentence: Geoffrey Moore, *Crossing the Chasm*, 1991
- Onlyness: Marty Neumeier, *Zag*, 2006
- Three kinds of enemy: Harry Dry, Exit Five, 2025
- Create a category, or play in one: Ramadan, Peterson, Lochhead and Maney, *Play Bigger*, 2016
- The five-second test: Anthony Pierri and Robert Kaminski, Fletch PMM

**6. Brand identity**

- Four dimensions of tone: Kate Moran, Nielsen Norman Group, 2016
- Collect widely, then make your own version: Harry Dry
- Naming exact inspirations for an AI builder: Anshu Chimala, Lenny's Newsletter, 2026
- Numbers over adjectives, and written refusals: My own brand notes

## In this repository

- `index.html` is the page with the pictures and the six steps.
- `skill/foundation/SKILL.md` is the guide the AI follows.
- `skill/foundation/1-jobs-to-be-done/` to `6-brand-identity/` each hold `STEP.md` (how the step is run) and `KNOWLEDGE.md` (the depth behind it). Step 6 also has the voice and visual guide templates.
- `tools/` builds the page and the pictures.

## Licence

Free to reuse and adapt with credit (CC BY 4.0). The name mark and the mountain artwork are not included. See [LICENSE.md](LICENSE.md).

Lina Debese. The mountain is Nanda Devi, drawn from open elevation data.
