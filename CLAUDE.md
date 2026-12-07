# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A single Claude Code skill, `brosplain`. The repo root **is** the skill directory: `SKILL.md` is the product, and Claude reads it whenever someone runs `/brosplain <topic or link>`. It's installed by a symlink, `~/.claude/skills/brosplain -> <this repo>`, so edits take effect on the next invocation with no build step.

Claude Code users can also install it as a plugin. The repo is its own one-plugin marketplace: `.claude-plugin/plugin.json` sets `"skills": "./"`, so the root `SKILL.md` is the plugin's only skill, and `.claude-plugin/marketplace.json` lists that plugin with `"source": "./"`. Install with `/plugin marketplace add amitbaz/brosplain`, then `/plugin install brosplain@brosplain`. Plugin skills are namespaced, so it's called as `/brosplain:brosplain`. Check the manifests with `claude plugin validate .`.

Other people install it with the `skills` CLI (`npx skills add amitbaz/brosplain -g -a claude-code codex antigravity`), for Claude Code, Codex and Antigravity. The CLI finds the root `SKILL.md` and copies the whole repo (minus `.git` and `__pycache__`) into each agent's skills folder, so keep the root lean. Keep `SKILL.md` agent-neutral too: say "the assistant", not "Claude", and refer to scripts by `<this skill's directory>`, never a `~/.claude` path.

The skill turns any topic or article into a conversation with the user's know-it-all friend ("bro"). The assistant is that friend, not an actor playing one. The two of them are just talking: when an idea needs a picture, the bro paints an everyday moment out loud ("let's say we're...", "imagine..."), picked because it works like the idea, and explains the idea in simple words, turn by turn, with a fixed color/marker layout for the terminal.

## Commands

There is no build, lint or dependency install. The script uses only the Python 3 standard library.

```bash
python3 scripts/rtl.py some-turn.md   # add right-to-left marks to a right-to-left turn
```

Tests are LLM-graded eval cases in `evals/`. With Claude Code v2.1.269 or later, the CLI can run them all, with and without the skill (real, billed model runs):

```bash
claude plugin eval . --allow-tools Write,Edit,Bash
```

The CLI writes its report under `evals/results/`. During development, the evals have so far been run with the `skill-creator` skill's loop instead: subagents per case, with and without the skill, graded and shown in its review viewer. Those results live outside the repo in `../brosplain-workspace/iteration-N/`. That folder also holds `check_turns.py`, which runs mechanical checks over an iteration's `turn-*.md` outputs (word counts, missing markers, real place names, banned phrases): `python3 ../brosplain-workspace/check_turns.py ../brosplain-workspace/iteration-N`.

## How the pieces fit

`SKILL.md` drives everything. The one script is a helper that `SKILL.md` tells the model to call for right-to-left languages, because a model can't do this job reliably on its own:

- **`scripts/rtl.py`**: for right-to-left languages, the model writes the turn to a file, runs this script, and sends the output. It inserts U+200F after markdown and diff prefixes (so blockquotes survive, and `diff` coloring if a code topic ever needs one) and between an English word and the punctuation after it. It deliberately skips punctuation followed by a digit, because an earlier version broke `1,000`.

The terminal layout contract is the table in `SKILL.md` under "How it looks":

- There is no 📍 line and no italic surroundings line. The everyday picture is set up in the bro's own speech ("let's say we're moving...", "imagine..."). The user found the 📍 line ("📍 *Sunday afternoon, early December. Kitchen table, a shoebox...*") confusing: it made the talk feel like a scene in a movie or a play.
- The bro's actions are short sentences between visible asterisks at the start of the speech they go with, written escaped (`\*Grabs a napkin.\* Okay, look.`) so the asterisks show instead of turning into italics. The user wanted a mark around each action: plain italics blurred into the surroundings lines, and bold italics still read as styling, not as an action. There is no action emoji: the user found 🤙 on every gesture annoying, and most of those gestures did nothing.
- Speech is plain text.
- `inline code` marks a new term the moment it's explained.
- Blockquotes with an emoji label are things the bro shows (a napkin, a phone), with ✅ and ❌ for good and bad lines.
- A worse-vs-better contrast is ❌/✅ emoji lines (not a text x, ✗ or ✔) inside such a block, never a `diff` block: the user found red `-` / green `+` lines read as code.
- There is no 💡 "key line" anymore (and no `underline.py`): the user dropped it.

`evals/`, the examples in `SKILL.md` and the "After" sample in `README.md` all depend on this contract, so change them together. `INSTALL.md` holds the install steps per agent; keep it in step with the manifests in `.claude-plugin/`. The README logo lives in `.github/assets/`: edit `logo.svg`, then re-render with `rsvg-convert -w 800 logo.svg -o logo.png` (the bubble text uses Chalkboard SE, which ships with macOS).

## Versioning and releases

One version number covers every install route. It lives in `.claude-plugin/plugin.json` (`"version"`), and only there: not in `marketplace.json` too. Claude Code plugin users get an update only when it changes, and pushing a new version to `main` makes `.github/workflows/release.yml` tag `vX.Y.Z` and publish a GitHub release with `brosplain.zip` (a `brosplain/` folder holding only `SKILL.md` and `scripts/`). The Gemini app and ChatGPT workspaces install from that zip.

**Any commit that changes `SKILL.md` or `scripts/` also bumps the version, in the same commit.** If you forget, the workflow fails with a reminder and nothing is released. Pick the bump by what a user of the skill would notice:

- **Major** (`2.0.0`): the conversation looks or starts differently in a way people have to relearn. That means changing the on-screen layout contract (markers, colors, block types), how it's invoked, or dropping something it used to do.
- **Minor** (`1.1.0`): something new they'll notice. New picture rules or example sets in `SKILL.md`, a new rule that changes how the bro talks, a new script, better handling of a language.
- **Patch** (`1.0.1`): fixes and small tweaks. Wording in `SKILL.md`, a bug in a script, tighter phrasing of an existing rule.

Changes only to `README.md`, `INSTALL.md`, `CLAUDE.md`, `evals/` or `.github/` don't touch the version and don't make a release.

## Rules that came from the user's feedback

These look arbitrary but were explicit requests. Don't relax them without asking:

- **Be the bro, not an actor.** `SKILL.md` used to frame the assistant as an actor on a stage with the user as audience and scene partner. The user wanted it to feel like a real talk between friends, not a play, so keep theatre words (stage, audience, character, illusion, props, script) out of `SKILL.md`.
- **The picture is spoken, never staged.** The 📍 when-and-where line and the italic surroundings lines are gone: the bro says "let's say we're..." or "imagine..." instead, and actions are only real things the bro does while talking (grab a napkin, show a phone), never things inside the imagined picture. The `narration-layout`/`markers` and `everyday-set` graders check this.
- **The idea first, the picture in the background.** The user found scenes where the setting took over: an opening about a dog that wouldn't sit, a chatbot story stacked on top, and the link between them never said. So the first spoken lines name the topic and say what it is, the bro says out loud what each thing in the place stands for, and the place gets no side stories. Anything in the picture (other people, actions, objects) appears only if it helps explain the topic. The `topic-first-match-said` grader checks this.
- **The picture carries the step that matters.** Evals explained by comparing two pizza places with a checklist on the box lid: it showed the checking, but you can't change a pizza place, so "change your thing, check again" had nothing to land on, and the lid's yes/no checks went against the "no single right answer" point just made. So `SKILL.md` has the model run every beat through the moment before keeping it, put the friends where the people in the idea stand, name what each block stands for, and make blocks back up the speech. The `scene-serves-idea` and `topic-first-match-said` graders check this.
- **No real places.** The picture and the examples name no city, country, neighborhood, street, train line or business. The skill started as an NYC café, and the user removed that.
- **Only two people, the bro and the user.** Other people show up only if they're part of the picture, and never talk. The bro never decides the user's reactions or words.
- **Never name the user unless they gave their name in the conversation.** Earlier versions kept inventing "Luke".
- **Simple language for non-native speakers, and assume no background knowledge.** Every name or term gets a few plain words the first time.
- **Any language, written like a native speaker would.** In languages with grammatical gender, don't assume the user's gender. RTL languages go through `rtl.py`.
- **A picture built from the idea, fresh every time.** There is no scene deck or dice script anymore: the user asked for clear rules plus a few examples, so the model builds each set itself from how the idea works (the steps in "The picture" in `SKILL.md`). A different idea gives a different place, which is where the variety comes from. The worked sets in `SKILL.md` (pancakes with the salt by the stove; a yard sale with an old mixer; the yeast lines in "How you talk") use topics that none of the eval cases cover, and the `fresh-details` grader checks that outputs don't copy them. If you change or add one, keep its topic out of the evals and update that grader.
- **A different shape every time, and every part connected.** The markers are a fixed alphabet, but the order of parts must change from one conversation to the next; an earlier version always produced 📍📍 plus an action line, "I read a piece", term, block, 💡, tease. Each turn finishes one idea before teasing the next, uses one picture per idea, and every block follows from the line before it. The `scene-serves-idea`, `one-idea-finished` and `not-the-default-shape` graders check this.
- **No full sample turn, but spoken rhythm.** `SKILL.md` used to end with a whole sample turn (index funds, plates in one box). The user removed it because the model copied its shape every time. Without it, replies drifted into 5–6-sentence written paragraphs and confusing blocks, which the user also dislikes: they want it to sound like natural speech. So `SKILL.md` teaches rhythm with a short not-this/this fragment (the yeast lines) and hard limits (three short sentences per chunk, a blank line after each), and blocks are optional, never mix the picture with the real thing, and the picture isn't stretched to cover every detail. Don't add a full sample turn back. The `short-paragraphs`, `example-blocks-fit` and `narration-layout` graders check this.

## Eval case format

Each case is `evals/<case-name>/` with:

- `prompt.md`: a settings block, then the exact user prompt. Keep free text out of the settings block, because the block ends at the first `---`.
- `case.yaml`: `schema_version: "1.1"` must be quoted.
- `graders/NN-*.md`: one assertion per file, each with the `type: llm / focus: trace / weight: 1` frontmatter.

The four English cases share most graders, copied into each case. When you change a rule in `SKILL.md`, update the matching grader in every case, plus each case's `expected_outcome`. `hebrew-vague-topic` has its own graders for language, RTL marks and gender-neutral forms.
