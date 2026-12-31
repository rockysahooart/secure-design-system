# Secure design system

A design system with security built into its parts, and a guide any AI agent can follow while it designs.

**[Start here](https://rockysahooart.github.io/secure-design-system/start/)** to get the Figma file and a prompt for your agent.

## The problem

Ask an AI agent for a payment screen, and you may get a nice form, a "Confirm" button, and a "Success!" message. It looks finished. But it might not say you've never paid this person, that you can't get the money back, or what happens if it fails.

Then a tired person taps the button, and we call it human error.

This project gives your agent a better starting point. **If you can undo it, keep it fast. If you can't, slow down and say why.**

## What it does

When your agent follows this guide, it's told to:

1. **Ask who could get hurt,** including people who never see the screen.
2. **Sort every action.** *Go* is easy to undo. *Glance* means we're not sure, or a mistake would be a small problem. *Stop* means it can't be undone, or someone could get hurt.
3. **Design with five parts** that already have their risky and failed versions.
4. **Use words that keep people safe,** like "Send $900 to Alex?" and not "Are you sure?"
5. **Tell you what the server has to check,** because a screen can't enforce security by itself.

It works for any industry, from a one-person bakery to a hospital or a bank.

## What you get

| | What it is | Who it's for |
|---|---|---|
| **[Figma file](https://www.figma.com/design/Ib4pzUNFCi3FoBmRSzy484?node-id=0-1)** | Ten components with their states and instructions, a review guide, and before and after examples | Designers |
| **[Prompt](PROMPT.md)** | Paste it into any AI agent. It includes the link to this repo | Everyone |
| **[AGENTS.md](AGENTS.md)** | Where your agent starts reading | AI agents |
| **[Skill](skills/secure-design-system/SKILL.md)** | The same guide, installed in Claude Code | People who'll use it often |
| **[Scanner](#3-run-only-the-scanner)** | Finds risky patterns in web code | Developers |

## The five parts

Each part pairs a security rule with a UX law.

| Part | What it does for people | Security rule | UX law |
|---|---|---|---|
| **Action** | Says what the button will do | Least privilege | Hick's Law |
| **Setting** | Starts out safe | Secure by default | Tesler's Law |
| **Status** | Admits when it doesn't know | Fail-safe defaults | Doherty Threshold |
| **Decision card** | Puts the proof beside the choice | Zero trust | Aesthetic-Usability Effect |
| **Receipt** | Says what happened and what's next | Audit trail | Peak-End Rule |

The rules and laws are well known. Pairing them this way is my own idea, not a standard. The Figma file also has smaller helpers, like a **proof row**, a **quick card** for easy choices, and a **change card** for reviews.

## The words

| Instead of | Write |
|---|---|
| Are you sure? | Send $900 to Alex? |
| Confirm | Send $900 |
| Something went wrong | It didn't go through. Your money is still in your account. |
| No results | We couldn't load your alerts. That doesn't mean it's quiet. |

[See all the words](skills/secure-design-system/references/writing.md)

## Pick how to use it

| You want to | Do this | You need |
|---|---|---|
| Try it now, with any AI | [Paste the prompt](#1-paste-the-prompt) | Any AI chat or agent |
| Use it often in Claude Code | [Install the skill](#2-install-the-skill-in-claude-code) | Claude Code |
| Only check your code | [Run the scanner](#3-run-only-the-scanner) | Python 3.8 or newer |

---

## 1. Paste the prompt

1. Copy the prompt from the **[start page](https://rockysahooart.github.io/secure-design-system/start/)** or from [PROMPT.md](PROMPT.md).
2. Paste it into your agent. There's nothing to fill in.
3. Answer its questions. It's told to show you every change it wants to make, and wait for your yes.
4. Paste its plan into the **[review sheet](https://rockysahooart.github.io/secure-design-system/review/)**. Say yes, no, or use your own words, then copy your answers back to your agent. Your plan stays in your browser.

**Using Figma?** Open the [Figma file](https://www.figma.com/design/Ib4pzUNFCi3FoBmRSzy484?node-id=0-1) and duplicate it to your drafts first. Then give your agent the link to your copy.

---

## 2. Install the skill in Claude Code

This makes the skill available in all your projects.

**First, download it.** You need [Git](https://git-scm.com/downloads) for this step. No Git? Choose **Code > Download ZIP** at the top of this page, unzip it, open a terminal in that folder, and skip the first two lines below.

### Linux or Mac

Open a terminal and run:

```bash
git clone https://github.com/rockysahooart/secure-design-system.git
cd secure-design-system
mkdir -p ~/.claude/skills
cp -r skills/secure-design-system ~/.claude/skills/
```

Check that it worked:

```bash
ls ~/.claude/skills/secure-design-system
```

### Windows

Open **PowerShell** from the Start menu and run:

```powershell
git clone https://github.com/rockysahooart/secure-design-system.git
cd secure-design-system
New-Item -ItemType Directory -Force "$HOME\.claude\skills"
Copy-Item -Recurse -Force "skills\secure-design-system" "$HOME\.claude\skills"
```

Check that it worked:

```powershell
Get-ChildItem "$HOME\.claude\skills\secure-design-system"
```

If you use Claude Code inside WSL, follow the Linux steps in your WSL terminal instead.

### Use it

You should see `SKILL.md` in the list. Now:

1. Open Claude Code in your own project. If it was already open, restart it.
2. Type this, and change the industry to yours:

> Use the secure-design-system skill to review our design system. We're a dental clinic with 12 people. Show me the report before you change anything.

**Only want it in one project?** Copy the same folder into `.claude/skills` inside that project.

**To update it,** run `git pull` in the folder you downloaded, then run the copy step again.

---

## 3. Run only the scanner

It reads web code and lists things to look into. It never changes your files, and it doesn't send them anywhere. Run it from the folder you downloaded.

**Linux or Mac**

```bash
python3 skills/secure-design-system/scripts/audit.py ~/my-app/src
```

**Windows**

```powershell
python skills/secure-design-system/scripts/audit.py "$HOME/my-app/src"
```

Change `my-app/src` to your own folder. To see it work first, use `examples/before`.

**Add your industry's risky words** with `--also`:

```bash
python3 skills/secure-design-system/scripts/audit.py ~/my-app/src --also "prescribe, discharge"
```

It reads `.jsx`, `.tsx`, `.js`, `.ts`, `.vue`, `.svelte`, `.html`, and `.astro` files. For phone apps or Figma files, use the prompt or the skill.

---

## If something goes wrong

| What you see | Try this |
|---|---|
| `git` isn't found | Install [Git](https://git-scm.com/downloads), or use **Download ZIP** |
| `python` isn't found on Windows | Try `py` instead, or install [Python](https://www.python.org/downloads/) |
| `python3` isn't found on Linux | On Ubuntu or Debian, run `sudo apt install python3` |
| Claude doesn't use the skill | Restart Claude Code, then ask for "the secure-design-system skill" by name |
| "Found no UI files to read" | Point it at the folder that holds your components |
| "No matches" | That doesn't mean it's safe. Use the prompt or the skill to check by hand |

## What's in here

| File | What it's for |
|---|---|
| [Start page](docs/start/index.html) | The link to send people |
| [PROMPT.md](PROMPT.md) | The prompt for any AI |
| [AGENTS.md](AGENTS.md) | Where an AI agent starts |
| [SKILL.md](skills/secure-design-system/SKILL.md) | The steps Claude follows |
| [Designing something new](skills/secure-design-system/references/designing.md) | The steps for a new screen or system |
| [Any industry](skills/secure-design-system/references/any-industry.md) | Five questions, and starting points for 20 industries |
| [Five parts](skills/secure-design-system/references/components.md) | Every version each part needs |
| [Team size](skills/secure-design-system/references/scale.md) | What changes from one person to a big company |
| [Scenarios](skills/secure-design-system/references/scenarios.md) | Six workplaces to test with |
| [Words](skills/secure-design-system/references/writing.md) | What to write instead of "Are you sure?" |
| [Testing](skills/secure-design-system/references/testing.md) | How to find out if it works |
| [Case study](docs/index.html) | The website, in one file |
| [Before](examples/before/SendMoney.jsx) and [after](examples/after/SendMoney.jsx) | The same screen, risky and then safer |

## What it can't do

- **It can't enforce anything.** Your server still has to check who someone is and what they're allowed to do.
- **It isn't a security audit.** It can miss things, and it can flag things that are fine.
- **It doesn't know your laws.** Ask your legal or compliance team which rules apply.
- **It isn't proven yet.** I haven't tested it with a team.

## Why I made it

**[Read the case study](https://rockysahooart.github.io/secure-design-system/)** for the full story.

I'm a product designer. Across banking, healthcare, and developer tools, I've worked on screens where a mistake affects a real person. This collects what I've learned into something other people can use.

Every scenario and example is made up. I built this with help from AI tools.

## Changing it

Run the tests after you change anything:

```bash
python3 -m unittest discover tests
```

On Windows, use `python` in place of `python3`.
