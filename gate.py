#!/usr/bin/env python3
"""Order-watch gate: should the AI wake up?

Prints {"wakeAgent": true} only while an order has
a tracking number and is not delivered. Free: no
network calls, no AI.
"""
import json
import os
from pathlib import Path

ORDERS = Path(os.environ.get("ORDERS_FILE", "orders.json"))

try:
    orders = json.loads(ORDERS.read_text())
    pending = [o["title"] for o in orders
               if o.get("tracking")
               and o.get("state") != "delivered"]
    result = {"wakeAgent": bool(pending),
              "pending": pending}
except (OSError, ValueError, KeyError,
        TypeError, AttributeError) as e:
    # A broken list must be looked at, not skipped.
    result = {"wakeAgent": True, "error": str(e)}
print(json.dumps(result))
