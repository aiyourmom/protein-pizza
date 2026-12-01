import os

TEXT = "One kilo of pizza, 138 grams of protein. The base is Greek-yogurt dough — 200 g yogurt, 180 g flour, no yeast, no waiting. Then 150 g part-skim mozzarella, 150 g sliced chicken breast, 50 g turkey pepperoni and one egg cracked on top, over 120 g passata. It bakes in a home oven at 220°C in 14 minutes — the crust turns golden and chewy, the cheese bubbles, the yolk runs into the sauce. It weighs a kilo, it eats like a cheat meal, and it still carries 138 grams of protein."


def main():
    if not 1 <= len(TEXT) <= 600 or not TEXT.strip():
        raise SystemExit("entry text outside the 1-600 char gate")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
