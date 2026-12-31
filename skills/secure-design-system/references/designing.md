# Designing something new

Use this when there's no design system yet, or when you're making a new screen. To review one that already exists, follow `SKILL.md` instead.

**The rule:** if you can undo it, keep it fast. If you can't, slow down and say why.

## 1. Ask first

Ask all of these at once, then wait. Skip any you already know. If you know enough to sort the actions, send that list along with your questions.

- What are you making, and who uses it?
- Who could get hurt who never sees the screen?
- How many people work there?
- What should it look like? A brand, a Figma file, or a screenshot helps.
- Which laws or company rules apply?

## 2. Sort the actions

List everything someone can do. Use the five questions in `any-industry.md` to find the risky ones. Give each a speed:

| Speed | When | Design it like this |
|---|---|---|
| **Go** | Easy to undo, and nobody gets hurt | One tap, with an undo |
| **Glance** | We're not sure, or a mistake would be a small problem | Show the proof first |
| **Stop** | It can't be undone, or someone could get hurt | Say what will happen, and offer a safer choice |

If you don't know, write "unknown." Show the person this list and wait for a yes before you draw anything.

## 3. Build from the five parts

Use `components.md` for the versions each part needs.

| When the screen has | Use |
|---|---|
| A button that does something | **Action** |
| A choice that stays on or off | **Setting** |
| Anything that gets checked or loaded | **Status** |
| A "Glance" action | **Status** beside the proof, then an **Action** |
| A "Stop" action | **Decision card** |
| The end of a "Stop" action | **Receipt** |

- **In Figma:** use the person's own components first. If they don't have any, ask them to duplicate the [starter file](https://www.figma.com/design/Ib4pzUNFCi3FoBmRSzy484?node-id=0-1) and send you the link to their copy. Use the variables, not loose colors. Never edit the original file.
- **In code:** start from `../assets/risk-tokens.json` and match it to their brand.

## 4. Write the words

Use `writing.md`. Name the button after what it does. Say what happens if it goes wrong. Write in the person's language, not the system's.

## 5. Draw what happens when it breaks

For every risky action, design all three:

1. It works.
2. Something changes. It's slow, it needs a second yes, or it's not your role.
3. It fails. Say what didn't happen, and what's still safe.

A screen isn't finished until its failed version is.

## 6. Check it, then hand it over

- Is anything unknown made to look safe?
- Can someone get out, or undo it, without hunting for it?
- Is there a step that doesn't protect anyone? Take it out.
- Does it work without color, with a keyboard, and with a screen reader?

Then give the person:

- The screens, including the failed ones
- The list of actions and their speeds
- What the server has to check for each risky action
- What you weren't sure about
- One small test to run with three people. See `testing.md`.
