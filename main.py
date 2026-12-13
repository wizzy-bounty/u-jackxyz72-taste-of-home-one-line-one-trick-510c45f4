import os
from pathlib import Path

DISH = "Mom's rendang"
TRICK = "toast grated coconut till dark, sweet and oily, then simmer till the sauce clings and fries the beef"
TWIST = "done when the spoon stands up and the whole table goes quiet."


def render_line() -> str:
    return f"{DISH}: {TRICK} — {TWIST}"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(render_line(), encoding="utf-8")


if __name__ == "__main__":
    main()
