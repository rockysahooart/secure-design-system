---
name: secure-design-system
description: Review the design system, component library, or UI kit someone already has, in any industry, and build security into its parts. Finds risky actions that look harmless, failures that look like success, missing states, and hidden role rules, then proposes tokens, component states, and wording that fit the system already there. Also guides new screens and new design systems from the start. Use when someone asks to make or design a UI or design system that is safer, more secure, or more trustworthy, or to add risk, approval, error, or audit states.
---

# Secure design system

Take the design system someone already has and help it carry more of the security, so the people using the product don't have to.

**The balance rule:** if you can undo it, keep it fast. If you can't, slow down and say why.

**Making something new?** Follow `references/designing.md` instead of the steps below. To review what already exists, keep reading.

## What this does and doesn't do

- It changes what the interface shows, asks, and says.
- It does not enforce anything. Hiding a button doesn't stop an attacker. For every rule that matters, name the server-side check that has to exist, and say if you couldn't confirm it.
- It is not a penetration test, a threat model, or a compliance review. Say so in the report.

## Steps

### 1. Learn the system that's already there

Find the components, tokens, and docs. Note the naming style, variant names, and framework. Read the real files before you suggest anything. If the system is only in Figma, use whatever Figma tools are available and work from its components and variables.

Also find out, from the files or by asking:
- What does the product do, and who uses it?
- Who could get hurt who isn't on the screen? A patient, a tenant, a student.
- How big is it? See `references/scale.md`.
- What's the worst thing someone could do by accident?
- Which laws or company rules apply? Ask. Don't guess, and don't say the product follows them.

Then use `references/any-industry.md` to turn the answers into a list of risky actions. It works for industries that aren't in its table.

### 2. List what people can do

Write down the actions the components allow: send, delete, share, approve, change access, export. For each one, answer three questions:

1. Can we undo it?
2. Who could get hurt if it's wrong?
3. How sure are we?

| Answers | Speed | What the UI does |
|---|---|---|
| Easy to undo, nobody hurt | **Go** | One tap, with an undo |
| Not sure, or a small problem if it's wrong | **Glance** | Show the proof first |
| Can't undo it, or someone could get hurt | **Stop** | Say what will happen, and offer a safer choice |

If you don't know an answer, write "unknown." Never guess that something is safe.

### 3. Run the scan

For code, run this from the skill's own folder:

```bash
python3 scripts/audit.py PATH_TO_COMPONENTS
```

Add the industry's own risky words with `--also`, such as `--also "prescribe, discharge"`. On Windows, use `python` or `py` in place of `python3`.

It only reads web code (`.jsx`, `.tsx`, `.js`, `.ts`, `.vue`, `.svelte`, `.html`, `.astro`). For anything else, like Swift, Kotlin, or a Figma file, skip the scan and check by hand.

It looks for patterns that often cause trouble. It reads text, so it misses things and it flags things that are fine. Open every file it names and decide for yourself. Drop the false alarms, and look for what it couldn't see.

### 4. Check the five parts

Compare the system with `references/components.md`. To try the parts on a real situation, use `references/scenarios.md`.

| Part | Security rule | UX law |
|---|---|---|
| Action | Least privilege | Hick's Law |
| Setting | Secure by default | Tesler's Law |
| Status | Fail-safe defaults | Doherty Threshold |
| Decision card | Zero trust | Aesthetic-Usability Effect |
| Receipt | Audit trail | Peak-End Rule |

For each, ask what happens when it works, when something changes, and when it fails. A missing state is a finding.

### 5. Write the report before changing anything

Use `assets/report-template.md`. Put the findings that could hurt someone first. For each one: where it is, what could happen to a real person, and the smallest fix.

Then stop and ask which fixes to make.

### 6. Make the changes they pick

- Extend what's there. Add a variant before you add a component. Keep their names, tokens, and file layout.
- Add meaning to tokens, not just colors. `assets/risk-tokens.json` is a starting point. Map it to their palette.
- Give each state its own words. A failed state must never fall back to success wording.
- Never use color alone. Pair it with words or an icon.
- Write in plain language. See `references/writing.md`.

### 7. Check your work

- Render every state, including the failed ones, and read the words out loud.
- Confirm that keyboard and screen reader users get the same warning and the same way out.
- Run the project's own tests, then run the scan again.
- List what still needs a server-side check, and what you couldn't verify.

## Rules to keep

- **Don't add friction everywhere.** If everything stops people, they stop reading. Taking out a useless warning counts as a fix.
- **Don't invent results.** Nothing here proves a design is safer until people try it. Suggest a test from `references/testing.md`.
- **Don't copy secrets** you find in files into the report. Say where they are.
