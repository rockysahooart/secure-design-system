// A made-up example of a risky action that looks harmless.
export function SendMoney({ amount, to, onSend }) {
  return (
    <div className="card">
      <p>Are you sure?</p>
      <button className="btn" onClick={() => onSend(amount, to).catch(() => {})}>
        Confirm
      </button>
    </div>
  );
}
