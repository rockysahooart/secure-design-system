# Secure design system

Point an AI agent at the design system you already have. It finds the places where someone could get hurt by a mistake, and helps you fix them using your own parts.

**The idea:** if you can undo it, keep it fast. If you can't, slow down and say why.

It works for any industry, from a one-person bakery to a hospital or a bank.

**[See the case study](https://rockysahooart.github.io/secure-design-system/)** to find out how it was made and why.

## What you'll get

A short report, with the worst problem first. For example:

| Where | What could happen to someone | Smallest fix | What the server has to check |
|---|---|---|---|
| `SendMoney.jsx` | The button says "Confirm," and failures are hidden. Someone could think rent was paid when it wasn't. | Name the button "Send $900," and add a failed version with its own words. | That this person can send this amount |

Then it asks which fixes you want. It's told not to change anything until you choose.

## Pick how to use it

| You want to | Do this | You need |
|---|---|---|
| Try it now, with any AI | [Paste the prompt](#1-paste-the-prompt) | Any AI chat or agent |
| Use it often in Claude Code | [Install the skill](#2-install-the-skill-in-claude-code) | Claude Code |
| Only check your code | [Run the scanner](#3-run-only-the-scanner) | Python 3.8 or newer |

---

## 1. Paste the prompt

1. Open **[PROMPT.md](PROMPT.md)** and copy the box.
2. Fill in the four lines at the top.
3. Paste it into your agent.

If your agent can't open files, attach screenshots or paste in your component code.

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

## How it thinks

It checks five parts. Each one pairs a security rule with a UX law.

| Part | What it does | Security rule | UX law |
|---|---|---|---|
| **Action** | Says what the button will do | Least privilege | Hick's Law |
| **Setting** | Starts out safe | Secure by default | Tesler's Law |
| **Status** | Admits when it doesn't know | Fail-safe defaults | Doherty Threshold |
| **Decision card** | Puts the proof beside the choice | Zero trust | Aesthetic-Usability Effect |
| **Receipt** | Says what happened and what's next | Audit trail | Peak-End Rule |

The rules and laws are well known. Pairing them this way is my own idea, not a standard.

## What's in here

| File | What it's for |
|---|---|
| [PROMPT.md](PROMPT.md) | The prompt for any AI |
| [SKILL.md](skills/secure-design-system/SKILL.md) | The steps Claude follows |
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

I'm a product designer. Across banking, healthcare, and developer tools, I've worked on screens where a mistake affects a real person. This collects what I've learned into something other people can use.

Every scenario and example is made up. I built this with help from AI tools.

## Changing it

Run the tests after you change anything:

```bash
python3 -m unittest discover tests
```

On Windows, use `python` in place of `python3`.
