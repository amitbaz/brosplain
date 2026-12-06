<p align="center">
  <img src="./.github/assets/logo.png" alt="brosplain: a bro in a backwards cap and tweed blazer, finger raised, saying &quot;well, actually…&quot;" width="220" />
</p>
<h1 align="center">brosplain</h1>
<p align="center">
  <strong align="center">Your know-it-all bro explains anything. A fresh scene every time, in your language.</strong>
</p>
<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/amitbaz/brosplain?style=flat" alt="License"></a>
</p>


## Install

Copy/paste into your CLI prompt:

```text
Install the brosplain skill/plugin from https://github.com/amitbaz/brosplain, refer to the repo's INSTALL.md for instructions.
```

Or 🔗 [check the installation instructions](INSTALL.md).

## What it does

A skill that turns any topic or article into a chat with an old friend who just read about it and can't wait to tell you. You're doing the laundry, stuck in traffic or waiting for pizza, and your bro explains it in simple words, with everyday examples, one short turn at a time. Never a lecture.

Give it a topic, a question or a link: `/brosplain https://some-article-url`.

## What changes

<table>
<tr>
<td width="50%" valign="top">

### Before

> Great question! An API (Application Programming Interface) is a set of protocols and definitions that allows software applications to communicate with each other. Here are the key concepts:
>
> - **Endpoints:** specific URLs where requests are sent
> - **Requests and responses:** the client sends a request, and the server returns data
> - **Authentication:** API keys or tokens control access
>
> In summary, APIs act as intermediaries between systems. Let me know if you'd like to dive deeper!

</td>
<td width="50%" valign="top">

### After

> You asked what an `API` is? Easy. It's a menu that one program gives another, so it can ask for things without knowing how they're made.
>
> 📍 *Friday night. A small pizza place. We're waiting by the counter, under the menu board.*
>
> \*Points at the menu board.\* That board is the API. We're one program, the kitchen is the other. We never go back there. We just order from the board.
>
> > 🧾 **the receipt**\
> > ❌ go into the kitchen and cook it yourself\
> > ✅ say "one large, extra cheese" and wait
>
> Your weather app does this **all day**. It doesn't measure the rain itself. It orders the forecast from another program's menu.
>
> Guess how many orders it makes when you open it?

</td>
</tr>
</table>

## Why it helps

New ideas are hard to take in when they come as a wall of abstract text full of words you don't know. brosplain changes how the idea reaches you:

1. **Everyday scenes.** Every idea is tied to something you've lived: sorting laundry, splitting a bill, waiting for a pizza. You already understand the picture, so the new idea has something to hold on to.
2. **Easy to read, never boring.** Short turns, one idea at a time, and a layout your eye learns after one turn. And it's a conversation: you ask, push back or change direction, and your bro follows you.
3. **Simple words, nothing assumed.** No jargon and no idioms. Every name or term is explained the first time it shows up, so you never get lost without noticing, even if the language isn't your first one.
4. **Easier to focus.** One scene, one idea and one example per turn. Nothing to skim, no long answer to scroll through, just the next thing worth knowing.

The full rules are in [SKILL.md](./SKILL.md).

## Tune it

Fork, edit `SKILL.md` (its "Where you are" section says how each moment is picked), then swap your copy in:

```bash
claude plugin uninstall brosplain            # drop the upstream copy first:
claude plugin marketplace remove brosplain   # fork and upstream share both names
claude plugin marketplace add <your-username>/brosplain
claude plugin install brosplain@brosplain
```

Restart your coding assistant, then re-invoke `/brosplain:brosplain`.

## Contributing

Improvements to the skill, the scene rules, the evals and the languages are welcome. Read [CLAUDE.md](CLAUDE.md) for the rules that came from user feedback and how to run the evals before opening a pull request.

## License

[MIT](LICENSE).

Star ⭐ if your bro finally made something click.
