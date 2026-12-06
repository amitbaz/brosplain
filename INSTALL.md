# Installing brosplain

The skill's helper scripts need `python3`. They use only the standard library. Using ChatGPT? [Jump to the ChatGPT steps](#chatgpt-no-coding-needed), no coding needed.

## Claude Code

As a plugin:

```text
/plugin marketplace add amitbaz/brosplain
/plugin install brosplain@brosplain
```

Call it with `/brosplain:brosplain <topic, question or link>`.

Or as a plain skill, called with `/brosplain`:

```bash
npx skills add amitbaz/brosplain -g -a claude-code
```

## claude.ai

1. Open [claude.ai/customize](https://claude.ai/customize) and go to **Plugins**.
2. Click **Add**, then **Add marketplace**, and enter `amitbaz/brosplain`.
3. Install **brosplain** from the list.

Turn on code execution in **Settings → Capabilities** so the skill can run its scripts.

## ChatGPT (no coding needed)

If someone shared a brosplain GPT link with you, just open it and start chatting. Nothing to install.

### From the plugin directory

1. In ChatGPT's sidebar, open **Plugins**.
2. Search for **brosplain** and click **Install**.
3. In any chat, ask: "brosplain how credit scores work", or paste a link.

Whether you can install plugins depends on your ChatGPT plan and, at work or school, on your workspace's settings.

### Build your own

To set it up yourself, you need three files from this repo. Open each link and click the download button (the arrow pointing down, at the top right of the file):

- [`chatgpt/instructions.md`](chatgpt/instructions.md): the text you paste into ChatGPT
- [`SKILL.md`](SKILL.md): the full rules
- [`scripts/set_the_scene.py`](scripts/set_the_scene.py): the dice that pick a new scene every time

Then pick one of the two ways below.

#### As a GPT (paid ChatGPT plan to build, then anyone can use it)

1. Go to [chatgpt.com/gpts/editor](https://chatgpt.com/gpts/editor) and open the **Configure** tab.
2. **Name:** `brosplain`. **Description:** `Your know-it-all bro explains anything. A fresh scene every time, in your language.`
3. **Instructions:** open `instructions.md`, copy all of it, and paste it in.
4. **Conversation starters:** a few you like, for example `What's the deal with inflation?`, `How do vaccines work?`, `Brosplain this article: ` (people add their link).
5. **Knowledge:** upload `SKILL.md` and `set_the_scene.py`.
6. **Capabilities:** turn on **Web Search** and **Code Interpreter & Data Analysis**. The rest can stay off.
7. Optional: click the picture circle and upload [the icon](.github/assets/icon.png).
8. Click **Create**. To share it, choose **Anyone with the link** (or the GPT Store) and send the link to friends. They don't need to set anything up.

#### As a Project (works on the free plan)

1. In ChatGPT's sidebar, click **New project** and call it `brosplain`.
2. Open the project's settings, find **Instructions**, and paste in all of `instructions.md`.
3. Add `SKILL.md` and `set_the_scene.py` as project files.
4. Start every brosplain chat inside this project. Just type a topic, a question or a link.

### Good to know

- There's no `/brosplain` command in ChatGPT. Just say what you want explained. Each new chat is a new day and a new scene.
- To step out of the scene, say "out of character".

## Codex and Antigravity

```bash
npx skills add amitbaz/brosplain -g -a codex antigravity
```

In Codex, call it with `$brosplain`. In Antigravity, just ask: "brosplain this to me: ...".

## Notes

- `-g` installs for your user, so the skill works in every project. Leave it out to install into the current project only.
- Leave out `-a` to choose from the agents found on your machine.
- Update with `npx skills update`. Remove with `npx skills remove brosplain`.
