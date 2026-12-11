import os

ENTRY = """BR540 at home, 10ml bottle. Twist: the burnt-sugar glow is ethyl maltol, not vanilla — that is the secret.

Concentrate, drops (perfumery suppliers sell all): ambroxan 40, iso E super (amberwood) 30, ethyl maltol 10% in DPG 25, hedione (jasmine air) 20, saffron tincture 10% 12, fir balsam absolute 8, cedarwood atlas 6, oakmoss 10% 3, ambergris tincture 6. Total 150 drops ≈ 3ml.

Order: dissolve ethyl maltol in warm DPG, add ambroxan and iso E, then hedione, saffron late so it stays bright, fir/cedar/oakmoss last. Rest 48h dark.

Dilute: 3ml concentrate + 7ml perfumer's alcohol = 30% extrait; daily wear 1.8ml + 8.2ml = 18%. Macerate sealed, dark, 14 days, shake daily; sharp saffron turning warm amber near day 10 means it settled.

Wear 2 sprays max, chest not neck; projects 6+ hours, blooms in heat. Store upright, cool, dark; use in 12 months. Patch-test: oakmoss/saffron can irritate."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
