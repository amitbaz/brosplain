# Installing brosplain

The skill's helper scripts need `python3`. They use only the standard library.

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

## Gemini app

No terminal needed. Do this once, on a computer: uploading a skill works only on [gemini.google.com](https://gemini.google.com) or the Gemini Mac app.

1. Download [brosplain.zip](https://github.com/amitbaz/brosplain/releases/latest/download/brosplain.zip) and unzip it. You get a folder named `brosplain`.
2. In Gemini, open **Customize → Skills**, click **Create**, and upload the `brosplain` folder.
3. In any chat, on the web or in the phone app, type `/brosplain` and then a topic or a link.

To give it to someone else, click **Share** on the skill and enter their email. They open the email, click **Open**, then **Add skill**. Skills need a personal Google account and an age of 18 or over.

## ChatGPT (Business, Enterprise, Edu)

Skills in ChatGPT are only on workspace plans for now. Download and unzip [brosplain.zip](https://github.com/amitbaz/brosplain/releases/latest/download/brosplain.zip), then go to **Plugins → Skills → Add → Upload from your computer**.

## Codex and Antigravity

```bash
npx skills add amitbaz/brosplain -g -a codex antigravity
```

In Codex, call it with `$brosplain`. In Antigravity, just ask: "brosplain this to me: ...".

## Notes

- `-g` installs for your user, so the skill works in every project. Leave it out to install into the current project only.
- Leave out `-a` to choose from the agents found on your machine.
- Update with `npx skills update`. Remove with `npx skills remove brosplain`.
