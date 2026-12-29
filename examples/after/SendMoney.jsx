// The same action, with the proof, a safer choice, and a failed state.
// The server still has to check permission and limits on every request.
import { useState } from "react";

export function SendMoney({ amount, to, isNewPerson, onSend, onWait }) {
  const [state, setState] = useState("ready");

  async function send() {
    setState("sending");
    try {
      await onSend(amount, to);
      setState("sent");
    } catch {
      setState("failed");
    }
  }

  if (state === "sent") {
    return <p role="status">You sent ${amount} to {to}.</p>;
  }

  return (
    <section className="decision-card" aria-labelledby="send-title">
      <h2 id="send-title">Send ${amount} to {to}?</h2>
      {isNewPerson && <p>You've never paid this person.</p>}
      {state === "failed" && (
        <p role="alert">We couldn't confirm that it was sent. Check your account before you try again.</p>
      )}
      <button className="action-stop" onClick={send} disabled={state === "sending"} aria-describedby="send-note">
        {state === "sending" ? "Sending..." : `Send $${amount}`}
      </button>
      <p id="send-note">You can't get this back once it's sent.</p>
      <button className="action-go" onClick={onWait} disabled={state === "sending"}>
        Wait until tomorrow
      </button>
    </section>
  );
}
