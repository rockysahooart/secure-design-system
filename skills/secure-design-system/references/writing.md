# Words that keep people safe

| Instead of | Write | Why |
|---|---|---|
| Are you sure? | Send $900 to Alex? | It names what's about to happen |
| Confirm | Send $900 | The button says what it does |
| Error 403 | You can't approve this. Ask a manager. | It gives a next step |
| Something went wrong | It didn't go through. Your money is still in your account. | It says what's safe |
| Something went wrong (it timed out) | We don't know yet if it went through. Don't send it again until we've checked. | It doesn't guess |
| No results | We couldn't load your alerts. That doesn't mean it's quiet. | A failure isn't good news |
| Success! | You sent $900 to Alex at 4:12 PM | It's a record |

- Say what happened, what didn't, and what to do next.
- Don't blame the person.
- Don't tell an attacker too much. "That email or password isn't right" is better than saying which one.
- Don't scare people about small things. Save strong words for real harm.

## Make sure each state owns its words

While this system was being built, the receipt for a failed payment said "You sent $900." The failed version had inherited its words from the one that worked. If a component takes a title or message, don't let a failed state fall back to the default. Require its own words, or build them into the state.
