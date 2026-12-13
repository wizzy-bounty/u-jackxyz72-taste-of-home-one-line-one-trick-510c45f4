import os

LINE = "Mom's rendang: toast grated coconut till dark, sweet and oily, then simmer till the sauce clings and fries the beef — done when the spoon stands up and the whole table goes quiet."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
