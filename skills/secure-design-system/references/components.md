# The five parts

The security rules and UX laws are well known. Pairing them this way is this project's own idea, not a standard.

## Action
**Least privilege** (only give people the access they need) with **Hick's Law** (more choices take longer to decide).

| State | Shows |
|---|---|
| Easy to undo | A quiet button, and "You can undo this" |
| Hard to undo | The strongest button on the screen, and what will happen |
| Not your role | Who can do it, and how to ask |
| Failed | What didn't happen, and what to do next |

- Name the button after the action: "Send $900," not "Confirm."
- Only one strong button per view.
- **Server check:** permission for this action, on every request.

## Setting
**Secure by default** (the safe choice is already picked) with **Tesler's Law** (someone has to carry the hard part).

| State | Shows |
|---|---|
| On from the start | That it's on, with no setup needed |
| Turned off | What the person loses, in plain words |
| Set by the company | That it's locked, and who can change it |

- **Server check:** the safe value applies even if the UI never sends one.

## Status
**Fail-safe defaults** (if you're not sure, stay on the safe side) with **Doherty Threshold** (people stay focused when a system answers fast).

| State | Shows |
|---|---|
| Checked | What was checked |
| Still checking | That nothing happens until it's done |
| Not sure | What nobody knows yet |
| Couldn't check | That the check failed, which is not the same as safe |

- An empty list and a list that didn't load must look different.
- **Server check:** when a check fails or times out, the risky action stays blocked.

## Decision card
**Zero trust** (never trust, always check) with the **Aesthetic-Usability Effect** (good-looking things seem more right than they are).

Holds the question, the proof, what isn't known, the action, and a safer choice.

| State | Shows |
|---|---|
| Ready | The proof beside the choice |
| Needs two people | Who else has to agree |
| A check failed | What's missing, and that nothing happened |

- If AI made a suggestion, say so, and show what it doesn't know.
- **Server check:** the second approval comes from a different person.

## Receipt
**Audit trail** (keep a record of who did what, and why) with the **Peak-End Rule** (people remember the hardest moment and the ending).

| State | Shows |
|---|---|
| Done | What happened, who decided, why, and what you can still do |
| Waiting | That nothing has happened yet |
| Not sure | That it might have gone through, and not to try again until it's checked. Use this for a timeout. |
| Failed | What's still safe, and what to do next. Only when you know it failed. |

- **Server check:** the record is saved by the server and can't be edited from the UI.
