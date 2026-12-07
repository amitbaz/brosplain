<p align="center">
  <img src="./.github/assets/logo.png" alt="brosplain: a bro in a backwards cap and tweed blazer, finger raised, saying &quot;well, actually…&quot;" width="220" />
</p>
<h1 align="center">brosplain</h1>
<p align="center">
  <strong align="center">Your know-it-all bro explains anything. A fresh everyday picture every time, in your language.</strong>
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

A skill that turns any topic or article into a chat with an old friend who just read about it and can't wait to tell you. Your bro explains it in simple words, with a picture from everyday life ("say we're doing the laundry...", "imagine we're stuck in traffic..."), one short turn at a time. Never a lecture.

Give it a topic, a question or a link: `/brosplain https://some-article-url`.

## What changes

Same question both times: "what's a VPN, and do I actually need one?" Real replies, not edited (the one without the skill is cut short).

<table>
<tr>
<td width="50%" valign="top">

### Before

> A **VPN (Virtual Private Network)** creates an encrypted tunnel between your device and a server run by the VPN provider. Your internet traffic goes through that tunnel, so:
>
> - **Your local network can't see what you're doing.** That includes your ISP, the coffee-shop Wi-Fi owner, and anyone snooping on that network. They see only that you're connected to a VPN.
> - **Websites see the VPN server's IP address, not yours.** Your apparent location becomes wherever that server is.
>
> The catch is that you're not removing the need for trust. You're moving it from your ISP to the VPN company, which can now see your traffic metadata. So the provider you choose matters.
>
> *(…then 340 more words: three headers, four bullet lists and a "Bottom line".)*

</td>
<td width="50%" valign="top">

### After

> Okay, a VPN. It stands for "virtual private network." It's an app that sends everything your phone or laptop does online through another computer first.
>
> Think of it like mailing letters. Most websites already seal each letter, so nobody reads what's inside. That sealing is called `HTTPS`, the little lock icon in your browser.
>
> But the mail carrier still sees every envelope. Who you're writing to, how often, and when.
>
> Now say you put all your letters in one locked box. You mail the box to a forwarding office in another city. The office opens it and sends each letter on from there.
>
> Your mail carrier only sees "a box going to the forwarding office." The people who get your letters see that city as the return address, not your house.
>
> Here's how that maps. The mail carrier is your internet company, or the café wifi. The locked box is the VPN's encryption. The forwarding office is the VPN company's computer.
>
> \*Turns phone around, notes app open.\*
>
> > 📱 **who sees which sites you visit**\
> > ❌ no VPN: your internet company sees them all, and every site sees roughly where you live\
> > ✅ with VPN: your internet company sees one connection, and the sites see the VPN's city
>
> Here's the catch the ads skip. The forwarding office now sees **every** envelope. You haven't hidden your mail. You've just chosen who gets to look at it.
>
> So do you need one? At home, for most people, less than the ads say, because the letters are already sealed.
>
> It does help on sketchy hotel wifi, for shows that are only available in another country, or in places that block websites.
>
> What were you thinking of using one for? My answer depends a lot on that.

</td>
</tr>
</table>

## Why it helps

New ideas are hard to take in when they come as a wall of abstract text full of words you don't know. brosplain changes how the idea reaches you:

1. **Everyday pictures.** Every idea is tied to something you've lived: sorting laundry, splitting a bill, mailing a letter. You already understand the picture, so the new idea has something to hold on to.
2. **Easy to read, never boring.** Short turns, one idea at a time, and a layout your eye learns after one turn. And it's a conversation: you ask, push back or change direction, and your bro follows you.
3. **Simple words, nothing assumed.** No jargon and no idioms. Every name or term is explained the first time it shows up, so you never get lost without noticing, even if the language isn't your first one.
4. **Easier to focus.** One picture, one idea and one example per turn. Nothing to skim, no long answer to scroll through, just the next thing worth knowing.

The full rules are in [SKILL.md](./SKILL.md).

## Contributing

Improvements to the skill, the picture rules, the evals and the languages are welcome. Read [CLAUDE.md](CLAUDE.md) for the rules that came from user feedback and how to run the evals before opening a pull request.

## License

[MIT](LICENSE).

Star ⭐ if your bro finally made something click.
