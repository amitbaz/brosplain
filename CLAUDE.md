# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A single Claude Code skill, `brosplain`. The repo root **is** the skill directory: `SKILL.md` is the product, and Claude reads it whenever someone runs `/brosplain <topic or link>`. It's installed by a symlink, `~/.claude/skills/brosplain -> <this repo>`, so edits take effect on the next invocation with no build step.

Claude Code users can also install it as a plugin. The repo is its own one-plugin marketplace: `.claude-plugin/plugin.json` sets `"skills": "./"`, so the root `SKILL.md` is the plugin's only skill, and `.claude-plugin/marketplace.json` lists that plugin with `"source": "./"`. Install with `/plugin marketplace add amitbaz/brosplain`, then `/plugin install brosplain@brosplain`. Plugin skills are namespaced, so it's called as `/brosplain:brosplain`. Check the manifests with `claude plugin validate .`.

Other people install it with the `skills` CLI (`npx skills add amitbaz/brosplain -g -a claude-code codex antigravity`), for Claude Code, Codex and Antigravity. The CLI finds the root `SKILL.md` and copies the whole repo (minus `.git` and `__pycache__`) into each agent's skills folder, so keep the root lean. Keep `SKILL.md` agent-neutral too: say "the assistant", not "Claude", and refer to scripts by `<this skill's directory>`, never a `~/.claude` path.

The skill turns any topic or article into an in-character conversation. Claude plays the user's know-it-all friend ("bro") in a random everyday-life scene and explains the idea in simple words, turn by turn, with a fixed color/marker layout for the terminal.

## Commands

There is no build, lint or dependency install. The scripts use only the Python 3 standard library.

```bash
python3 scripts/set_the_scene.py                  # deal three candidate scenes and two openings (run it a few times to see the variety)
python3 scripts/underline.py "own a little of everything"   # make the 💡 line's underline
python3 scripts/rtl.py some-turn.md               # add right-to-left marks to a Hebrew/Arabic turn
```

Tests are LLM-graded eval cases in `evals/`. With Claude Code v2.1.269 or later, the CLI can run them all, with and without the skill (real, billed model runs):

```bash
claude plugin eval . --allow-tools Write,Edit,Bash
```

The CLI writes its report under `evals/results/`. During development, the evals have so far been run with the `skill-creator` skill's loop instead: subagents per case, with and without the skill, graded and shown in its review viewer. Those results live outside the repo in `../brosplain-workspace/iteration-N/`. That folder also holds `check_turns.py`, which runs mechanical checks over an iteration's `turn-*.md` outputs (word counts, missing markers, real place names, banned phrases): `python3 ../brosplain-workspace/check_turns.py ../brosplain-workspace/iteration-N`.

## How the pieces fit

`SKILL.md` drives everything. The three scripts are helpers that `SKILL.md` tells the model to call at specific moments. They exist because a model can't do these jobs reliably on its own:

- **`scripts/set_the_scene.py`**: models pick the same place and open the same way every time, so this rolls dice over 16 everyday-life sets (laundromat, traffic, kitchen...) and 8 ways to open (the problem first, a guess, a small story...). It prints *ingredients*, not lines: three candidate sets (where, when, what the two friends are doing, background details, two things at hand with emoji), two openings, and the layout of the opening: what comes first on screen (voice, action or place) and whether the 💡 line comes now or in a later reply. The layout dice exist because, even with the rest, openings kept starting with two 📍 lines and putting the 💡 line in the first reply. The model picks the set where the idea already happens in front of it, so the scene works as the example instead of getting in the way. Every "thing at hand" must be something you could really write on, show or line up (the user objected to a before/after list written "on the mirror"). `SKILL.md` runs it on every new `/brosplain` and never on follow-up messages.
- **`scripts/underline.py`**: Markdown has no underline. This adds U+0332 to letters and digits only, because underlined spaces and punctuation showed up as smudges in the terminal. Used for the single 💡 "remember this" line. `SKILL.md` skips it for RTL and CJK scripts.
- **`scripts/rtl.py`**: for right-to-left languages, the model writes the turn to a file, runs this script, and sends the output. It inserts U+200F after markdown and diff prefixes (so blockquotes and red/green `diff` coloring survive) and between an English word and the punctuation after it. It deliberately skips punctuation followed by a digit, because an earlier version broke `1,000`.

The terminal layout contract is the table in `SKILL.md` under "How it looks on screen":

- 📍 marks surroundings lines and 🤙 marks the bro's actions; each is its own italic line.
- Speech is plain text.
- `inline code` marks a new term the moment it's explained.
- Blockquotes with an emoji label are props, with ✅ and ❌ for good and bad lines.
- `diff` blocks show contrasts.
- 💡 plus bold underlined text is the key line.

`evals/`, `scripts/set_the_scene.py`, the example in `SKILL.md` and the "After" sample in `README.md` all depend on this contract, so change them together. `INSTALL.md` holds the install steps per agent; keep it in step with the manifests in `.claude-plugin/`. The README logo lives in `.github/assets/`: edit `logo.svg`, then re-render with `rsvg-convert -w 800 logo.svg -o logo.png` (the bubble text uses Chalkboard SE, which ships with macOS).

## Versioning and releases

One version number covers every install route. It lives in `.claude-plugin/plugin.json` (`"version"`), and only there: not in `marketplace.json` too. Claude Code plugin users get an update only when it changes, and pushing a new version to `main` makes `.github/workflows/release.yml` tag `vX.Y.Z` and publish a GitHub release with `brosplain.zip` (a `brosplain/` folder holding only `SKILL.md` and `scripts/`). The Gemini app and ChatGPT workspaces install from that zip.

**Any commit that changes `SKILL.md` or `scripts/` also bumps the version, in the same commit.** If you forget, the workflow fails with a reminder and nothing is released. Pick the bump by what a user of the skill would notice:

- **Major** (`2.0.0`): the conversation looks or starts differently in a way people have to relearn. That means changing the on-screen layout contract (markers, colors, block types), how it's invoked, or dropping something it used to do.
- **Minor** (`1.1.0`): something new they'll notice. New sets or props in `set_the_scene.py`, a new rule that changes how the bro talks, a new script, better handling of a language.
- **Patch** (`1.0.1`): fixes and small tweaks. Wording in `SKILL.md`, a bug in a script, tighter phrasing of an existing rule.

Changes only to `README.md`, `INSTALL.md`, `CLAUDE.md`, `evals/` or `.github/` don't touch the version and don't make a release.

## Rules that came from the user's feedback

These look arbitrary but were explicit requests. Don't relax them without asking:

- **No real places.** The scene and the examples name no city, country, neighborhood, street, train line or business. The skill started as an NYC café, and the user removed that.
- **Only two people, the bro and the user.** Strangers stay in the background. The scene never decides the user's reactions or words.
- **Never name the user unless they gave their name in the conversation.** Earlier versions kept inventing "Luke".
- **Simple language for non-native speakers, and assume no background knowledge.** Every name or term gets a few plain words the first time.
- **Any language, written like a native speaker would.** In languages with grammatical gender, don't assume the user's gender. RTL languages go through `rtl.py`.
- **A fresh scene every time.** The example in `SKILL.md` (moving day, a couch on the stairs, plates in boxes) is deliberately *not* one of the 16 sets in `set_the_scene.py`, and the `fresh-details` grader checks that outputs don't copy it. If you change the example, keep it out of the deck and update that grader.
- **A different shape every time, and every part connected.** The markers are a fixed alphabet, but the order of parts must change from one conversation to the next; an earlier version always produced 📍📍🤙, "I read a piece", term, block, 💡, tease. Each turn finishes one idea before teasing the next, uses one picture per idea, and every block and 💡 line follows from the line before it (the 💡 line uses only words already said). The `scene-serves-idea`, `key-line-earned`, `one-idea-finished` and `not-the-default-shape` graders check this.

## Eval case format

Each case is `evals/<case-name>/` with:

- `prompt.md`: a settings block, then the exact user prompt. Keep free text out of the settings block, because the block ends at the first `---`.
- `case.yaml`: `schema_version: "1.1"` must be quoted.
- `graders/NN-*.md`: one assertion per file, each with the `type: llm / focus: trace / weight: 1` frontmatter.

The four English cases share most graders, copied into each case. When you change a rule in `SKILL.md`, update the matching grader in every case, plus each case's `expected_outcome`. `hebrew-vague-topic` has its own graders for language, RTL marks and gender-neutral forms.
