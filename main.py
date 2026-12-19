import os

RECIPE = """Midnight Coffee-Vanilla, inspired by Black Opium's notes. 30 g batch, ~13% eau de parfum.

Weigh (0.01 g scale) into a clean glass bottle:
- Perfumer's alcohol: 26.10 g
- Vanilla absolute: 0.90 g
- Coffee CO2 extract: 0.60 g
- Cedarwood oil: 0.60 g
- Jasmine absolute: 0.45 g
- Orange blossom absolute: 0.45 g
- Patchouli oil: 0.45 g
- Pear accord: 0.30 g
- Pink pepper oil: 0.15 g
Total 30.00 g.

Method:
1. Add alcohol, then vanilla, coffee, cedarwood and patchouli; swirl until dissolved.
2. Add jasmine, orange blossom and pear accord; pink pepper last, so its sparkle stays bright.
3. Cap, shake 30 seconds. Macerate in a dark cupboard 3-4 weeks, shaking gently daily the first week.
4. Rest 48 hours, filter through a coffee filter into a spray bottle, cure one more week before wearing.

Safety: patch-test a dab on the inner elbow, wait 24 hours; stop if redness or itching appears. Keep from eyes, broken skin and flame; external use only.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
