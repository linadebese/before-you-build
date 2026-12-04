# Before You Build

Talk your product idea through with an AI before you build it. It asks six questions over about 90 minutes, and you leave with one page to build from.

![A route up a mountain with six camps, one for each question, and a flag at the top marked ready to build.](assets/before-you-build-1080x1350.png)

## Why

Thirteen days into building Wireside, which emails you when an event in your city fits your taste, I asked my AI team for our list of competitors, and there wasn't one. We had screens and a name by then. "I think we're building this product backwards," I told them.

The looking took a day and mostly agreed with me, but it also showed that the promise I was making held up in one city out of four. So now the looking comes first, and it happens as a conversation.

## The six questions

1. What are people trying to do?
2. What do they do now?
3. What do they say about it?
4. Who else is fixing it?
5. What will people think you are?
6. What should it feel like?

## How it goes

Three sittings of about 30 minutes. In the first you talk. Then the AI goes off and reads reviews, forums and about ten products like yours. In the second you react to what it found. In the third you decide, and it finishes your page.

You can stop whenever you like. It remembers where you were, and anything you skipped comes back next time.

## Start

It runs in Claude Code.

1. Copy the folder `skill/foundation` into `~/.claude/skills`.
2. Open your product's folder in Claude Code. An empty one is fine.
3. Say `start the foundation`.

To pick it up again later, say `continue the foundation`.

## In this repository

- `index.html` is the page with the picture and the six questions. Open it in a browser.
- `skill/foundation/` is what the AI follows: how to interview, one file per question, and the two templates it fills in.
- `tools/` builds the picture.

## Credits

The questions lean on Clayton Christensen (what people are trying to do), April Dunford (what they do now, and what people will think you are), Bob Moesta (what they say about it), and Lochhead, Ramadan and Maney (whether to invent a category). The 90 minutes is a plan that nobody has timed yet.

The mountain is Nanda Devi, drawn from open elevation data.

Lina Debese
