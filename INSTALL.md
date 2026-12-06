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

## Codex and Antigravity

```bash
npx skills add amitbaz/brosplain -g -a codex antigravity
```

In Codex, call it with `$brosplain`. In Antigravity, just ask: "brosplain this to me: ...".

## Notes

- `-g` installs for your user, so the skill works in every project. Leave it out to install into the current project only.
- Leave out `-a` to choose from the agents found on your machine.
- Update with `npx skills update`. Remove with `npx skills remove brosplain`.
