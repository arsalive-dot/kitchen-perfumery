import os

ENTRY = """Kitchen Perfumery — inspired by La Vie Est Belle (30 g bottle)
Weigh on a 0.1 g scale into a glass spray bottle:
Top: blackcurrant fragrance oil 0.6 g; pear fragrance oil 0.6 g.
Heart: iris fragrance oil 0.8 g; jasmine fragrance oil 0.7 g; orange blossom fragrance oil 0.5 g.
Base: praline fragrance oil 0.9 g; vanilla fragrance oil 0.8 g; patchouli essential oil 0.4 g; tonka bean fragrance oil 0.7 g.
Carrier: perfumer's alcohol 24.0 g (30.0 g total).
Mix: add base oils first, then heart, then top; swirl 20 seconds. Pour in alcohol, cap, shake 30 seconds until clear.
Macerate: rest capped in a dark cupboard 14 days, shaking once a day for the first 7 days, then leave undisturbed.
Patch test: dab a drop inside your elbow, wait 24 hours, and do not wear it if skin reddens or itches.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
