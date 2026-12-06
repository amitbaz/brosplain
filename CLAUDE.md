# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A single Claude Code skill, `brosplain`. The repo root **is** the skill directory: `SKILL.md` is the product, and Claude reads it whenever someone runs `/brosplain <topic or link>`. It's installed by a symlink, `~/.claude/skills/brosplain -> <this repo>`, so edits take effect on the next invocation with no build step.

Claude Code users can also install it as a plugin. The repo is its own one-plugin marketplace: `.claude-plugin/plugin.json` sets `"skills": "./"`, so the root `SKILL.md` is the plugin's only skill, and `.claude-plugin/marketplace.json` lists that plugin with `"source": "./"`. Install with `/plugin marketplace add amitbaz/brosplain`, then `/plugin install brosplain@brosplain`. Plugin skills are namespaced, so it's called as `/brosplain:brosplain`. Check the manifests with `claude plugin validate .`.

ChatGPT users get it as a plugin from the ChatGPT plugin directory, or as a custom GPT. Both live in `chatgpt/` (see "ChatGPT version" below).

Other people install it with the `skills` CLI (`npx skills add amitbaz/brosplain -g -a claude-code codex antigravity`), for Claude Code, Codex and Antigravity. The CLI finds the root `SKILL.md` and copies the whole repo (minus `.git` and `__pycache__`) into each agent's skills folder, so keep the root lean. Keep `SKILL.md` agent-neutral too: say "the assistant", not "Claude", and refer to scripts by `<this skill's directory>`, never a `~/.claude` path.

The skill turns any topic or article into an in-character conversation. Claude plays the user's know-it-all friend ("bro") in a random everyday-life scene and explains the idea in simple words, turn by turn, with a fixed color/marker layout for the terminal.

## Commands

There is no build, lint or dependency install. The scripts use only the Python 3 standard library.

```bash
python3 scripts/set_the_scene.py                  # deal a random scene (run it a few times to see the variety)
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

- **`scripts/set_the_scene.py`**: models pick the same place every time, so this rolls dice over 16 everyday-life sets (laundromat, traffic, kitchen...). It prints *ingredients*, not lines: where, when, what the two friends are doing, background details, and two example props with emoji. `SKILL.md` runs it on every new `/brosplain` and never on follow-up messages. The props' emoji feed the example-block labels.
- **`scripts/underline.py`**: Markdown has no underline. This adds U+0332 to letters and digits only, because underlined spaces and punctuation showed up as smudges in the terminal. Used for the single 💡 "remember this" line. `SKILL.md` skips it for RTL and CJK scripts.
- **`scripts/rtl.py`**: for right-to-left languages, the model writes the turn to a file, runs this script, and sends the output. It inserts U+200F after markdown and diff prefixes (so blockquotes and red/green `diff` coloring survive) and between an English word and the punctuation after it. It deliberately skips punctuation followed by a digit, because an earlier version broke `1,000`.

The terminal layout contract is the table in `SKILL.md` under "How it looks on screen":

- 📍 marks surroundings lines and 🤙 marks the bro's actions; each is its own italic line.
- Speech is plain text.
- `inline code` marks a new term the moment it's explained.
- Blockquotes with an emoji label are props, with ✅ and ❌ for good and bad lines.
- `diff` blocks show contrasts.
- 💡 plus bold underlined text is the key line.

`evals/`, `scripts/set_the_scene.py`, the example in `SKILL.md`, the "After" sample in `README.md` and `chatgpt/instructions.md` all depend on this contract, so change them together.

**ChatGPT version.** `chatgpt/instructions.md` is the text pasted into a custom GPT's or a ChatGPT Project's **Instructions** box, with `SKILL.md` and `scripts/set_the_scene.py` uploaded as knowledge files (steps in `INSTALL.md`). It's a condensed copy of the rules, because the GPT instructions box holds at most 8,000 characters (check with `wc -m chatgpt/instructions.md`). It tells the model to treat `SKILL.md` as the full rulebook and overrides the terminal-only parts: it runs the dice through ChatGPT's Python tool from `/mnt/data`, fetches links with web search, and skips `underline.py` and `rtl.py` (the 💡 line is bold only, and right-to-left text is left to ChatGPT's web page, which renders Markdown itself; this hasn't been tested with Hebrew yet). When you change a rule in `SKILL.md`, update this file too.

**ChatGPT plugin directory.** The skill is also packaged as a skills-only ChatGPT plugin (no MCP server). OpenAI wants `plugin.json` at the ZIP root and the skill under `skills/brosplain/`, which doesn't match this repo's layout, so `python3 chatgpt/build_plugin.py` assembles `dist/brosplain-chatgpt-<version>.zip` from `chatgpt/plugin.json`, `SKILL.md`, `scripts/*.py` and `.github/assets/icon.png`, after checking the listing limits (display name and short description at most 30 characters, up to 3 starter prompts, and so on). `dist/` is gitignored. To release:

1. Bump `version` in `chatgpt/plugin.json` (every update needs a new ZIP and a new version).
2. Run `python3 chatgpt/build_plugin.py`.
3. Upload the ZIP at [platform.openai.com/plugins](https://platform.openai.com/plugins), fix anything the **Metadata & Skills** checks flag, and submit for review. Publishing needs a verified individual or business identity in the OpenAI organization's settings.
4. After approval, publish from the dashboard.

The icon is `.github/assets/icon.svg`, a square crop of the logo's head without the speech bubble. Re-render with `rsvg-convert -w 512 icon.svg -o icon.png`. `chatgpt/PRIVACY.md` is the privacy policy the listing links to; keep it true if the skill ever starts sending data anywhere. `INSTALL.md` holds the install steps per agent; keep it in step with the manifests in `.claude-plugin/`. The README logo lives in `.github/assets/`: edit `logo.svg`, then re-render with `rsvg-convert -w 800 logo.svg -o logo.png` (the bubble text uses Chalkboard SE, which ships with macOS).

## Rules that came from the user's feedback

These look arbitrary but were explicit requests. Don't relax them without asking:

- **No real places.** The scene and the examples name no city, country, neighborhood, street, train line or business. The skill started as an NYC café, and the user removed that.
- **Only two people, the bro and the user.** Strangers stay in the background. The scene never decides the user's reactions or words.
- **Never name the user unless they gave their name in the conversation.** Earlier versions kept inventing "Luke".
- **Simple language for non-native speakers, and assume no background knowledge.** Every name or term gets a few plain words the first time.
- **Any language, written like a native speaker would.** In languages with grammatical gender, don't assume the user's gender. RTL languages go through `rtl.py`.
- **A fresh scene every time.** The example in `SKILL.md` (moving day, a couch on the stairs, plates in boxes) is deliberately *not* one of the 16 sets in `set_the_scene.py`, and the `fresh-details` grader checks that outputs don't copy it. If you change the example, keep it out of the deck and update that grader.

## Eval case format

Each case is `evals/<case-name>/` with:

- `prompt.md`: a settings block, then the exact user prompt. Keep free text out of the settings block, because the block ends at the first `---`.
- `case.yaml`: `schema_version: "1.1"` must be quoted.
- `graders/NN-*.md`: one assertion per file, each with the `type: llm / focus: trace / weight: 1` frontmatter.

The three English cases share most graders, copied into each case. When you change a rule in `SKILL.md`, update the matching grader in every case, plus each case's `expected_outcome`. `hebrew-vague-topic` has its own graders for language, RTL marks and gender-neutral forms.
