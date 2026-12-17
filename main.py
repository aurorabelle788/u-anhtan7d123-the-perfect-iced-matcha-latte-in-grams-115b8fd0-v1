import os

TEXT = """Iced Matcha Latte
4g ceremonial matcha, 60g water, 180g cold whole milk, 12g simple syrup, 120g ice.
1. Sift matcha into a bowl, add water, and whisk briskly in a W motion for 20-30 seconds until smooth, frothy, and lump-free.
2. Put syrup and milk in a tall glass, stir, and fill with ice.
3. Pour matcha slowly over the ice to layer it; stir before drinking.
Tip: Whisk with 75°C water - never boiling, which turns matcha bitter.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
