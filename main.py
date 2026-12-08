import json
import os
from pathlib import Path

GATE_MAX = 200


def main() -> None:
    here = Path(__file__).resolve().parent
    raw = (here / "entry.txt").read_text(encoding="utf-8")
    line = raw.strip()
    if not line:
        raise SystemExit("entry.txt holds no usable line")
    if len(line) > GATE_MAX:
        raise SystemExit(f"line is {len(line)} chars, gate allows {GATE_MAX}")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(line, encoding="utf-8")
    print(json.dumps({"wrote": str(target), "chars": len(line), "gate": "pass"}))


if __name__ == "__main__":
    main()
