# Secure design system

A skill for Claude that reviews the design system you already have and helps you build security into its parts.

**The idea:** if you can undo it, keep it fast. If you can't, slow down and say why.

## Why I made it

I'm a product designer. Across banking, healthcare, and developer tools, I've worked on screens where a mistake affects a real person. This skill collects what I've learned into something other people can use on their own systems.

## What it does

1. Reads your components, tokens, and docs.
2. Lists what people can do, and what can't be undone.
3. Looks for risky actions that look harmless, and failures that look like success.
4. Writes a report, with the things that could hurt someone first.
5. Changes only what you pick, using your own names and tokens.

## Use it

From your project's folder, copy the skill in:

```bash
git clone https://github.com/rockysahooart/secure-design-system /tmp/secure-design-system
mkdir -p .claude/skills
cp -r /tmp/secure-design-system/skills/secure-design-system .claude/skills/
```

Then ask Claude Code:

> Review our design system for security. Show me the report before you change anything.

You can also run the scan by itself. It needs Python 3 and nothing else:

```bash
python3 .claude/skills/secure-design-system/scripts/audit.py path/to/your/components
```

## The five parts

| Part | Security rule | UX law |
|---|---|---|
| **Action** | Least privilege | Hick's Law |
| **Setting** | Secure by default | Tesler's Law |
| **Status** | Fail-safe defaults | Doherty Threshold |
| **Decision card** | Zero trust | Aesthetic-Usability Effect |
| **Receipt** | Audit trail | Peak-End Rule |

The rules and laws are well known. Pairing them this way is my own idea, not a standard.

## What it can't do

- **It can't enforce anything.** The server still has to check who someone is and what they're allowed to do.
- **It isn't a security audit.** The scan reads text, so it misses problems and flags things that are fine.
- **It isn't proven yet.** I haven't tested it with a team. `references/testing.md` has a small way to start.

## Check that it works

```bash
python3 -m unittest discover tests
```

Every scenario and example is made up. I built this with help from AI tools.
