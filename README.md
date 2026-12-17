# Order-watch gate

A tiny free script that decides whether an AI agent needs to run at all.

**The problem:** an AI agent that checks package tracking pages every few hours burns AI usage, even when nothing changed or nothing is left to track.

**The fix:** run this script first. It reads your list of orders and prints one line of JSON:

- `{"wakeAgent": false, ...}`: every order is delivered, or has no tracking number yet. Skip the AI run. Cost: nothing.
- `{"wakeAgent": true, "pending": [...]}`: at least one order is still on the way. Run the AI agent.
- `{"wakeAgent": true, "error": "..."}`: the order list is missing or broken. Wake the agent so a person looks at it.

It makes no network calls and uses no AI.

## Use it

```bash
ORDERS_FILE=sample-orders.json python3 gate.py
```

Your orders file is a JSON list. Each order needs `title`, `tracking` and `state` (use `"delivered"` once it arrives). See `sample-orders.json` (made-up data).

## Wire it to your scheduler

Run `gate.py` on a schedule (cron, launchd, a task runner). Only when the last line it prints has `"wakeAgent": true`, start your AI agent and have it:

1. open the carrier page for each pending order,
2. update your orders file (status, state, `"delivered"` when done),
3. tell you only what matters: delivered, out for delivery, delayed, or misrouted.

The AI step is yours to build with the agent tool you use; this repo only contains the gate.

## Notes

- Tested with the sample file, an all-delivered list, a missing file, broken JSON and a malformed entry.
- Do not put passport, ID, card or account numbers in your orders file.
- MIT licensed: use it, change it, share it.
