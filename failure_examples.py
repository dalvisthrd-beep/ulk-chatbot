"""Write logs/failure_examples.md: a few REAL examples of each failure type taken from the chat logs
(gibberish, unknown programme, no answer, low confidence, outside the brochures, thumbs down).
Use it after students have used the bot:  python failure_examples.py   - paste the examples in your report / add them as training phrases."""
import os
import sys

import usage_log

if __name__ == "__main__":
    per = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    md = usage_log.examples_markdown(per)
    os.makedirs(usage_log.DIR, exist_ok=True)
    path = os.path.join(usage_log.DIR, "failure_examples.md")
    open(path, "w", encoding="utf-8").write(md)
    print(md)
    print("saved:", path)
