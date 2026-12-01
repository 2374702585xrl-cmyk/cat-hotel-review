import os

LINE = '★☆☆☆☆ — Room service (the human) took six hours to refill my bowl and the bed (his pillow) was lumpy; would tolerate again for treats.'

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

# Entry for the make.fun bounty: Cat Hotel Review: One Line, No Mercy (final)
