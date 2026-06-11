import pandas as pd
import numpy as np

np.random.seed(42)

plants_data = []

plant_types = {
    'Rose': {'color': 'red', 'growth': 'full_sun', 'base_leaf_length': 5, 'base_leaf_width': 3, 'base_stem_height': 100, 'base_flower_size': 8},
    'Tulip': {'color': 'yellow', 'growth': 'partial_shade', 'base_leaf_length': 15, 'base_leaf_width': 4, 'base_stem_height': 30, 'base_flower_size': 6},
    'Sunflower': {'color': 'yellow', 'growth': 'full_sun', 'base_leaf_length': 20, 'base_leaf_width': 15, 'base_stem_height': 200, 'base_flower_size': 25},
    'Lavender': {'color': 'purple', 'growth': 'full_sun', 'base_leaf_length': 3, 'base_leaf_width': 1, 'base_stem_height': 60, 'base_flower_size': 2},
    'Fern': {'color': 'green', 'growth': 'shade', 'base_leaf_length': 25, 'base_leaf_width': 8, 'base_stem_height': 40, 'base_flower_size': 0},
    'Cactus': {'color': 'green', 'growth': 'full_sun', 'base_leaf_length': 0, 'base_leaf_width': 0, 'base_stem_height': 50, 'base_flower_size': 5},
    'Orchid': {'color': 'white', 'growth': 'partial_shade', 'base_leaf_length': 12, 'base_leaf_width': 5, 'base_stem_height': 45, 'base_flower_size': 7},
    'Daisy': {'color': 'white', 'growth': 'full_sun', 'base_leaf_length': 8, 'base_leaf_width': 3, 'base_stem_height': 35, 'base_flower_size': 5},
    'Lily': {'color': 'pink', 'growth': 'partial_shade', 'base_leaf_length': 15, 'base_leaf_width': 4, 'base_stem_height': 80, 'base_flower_size': 10},
    'Mint': {'color': 'green', 'growth': 'partial_shade', 'base_leaf_length': 4, 'base_leaf_width': 2, 'base_stem_height': 25, 'base_flower_size': 1}
}

for plant_name, characteristics in plant_types.items():
    for i in range(1000):
        leaf_length = max(0, np.random.normal(characteristics['base_leaf_length'], characteristics['base_leaf_length'] * 0.15))
        leaf_width = max(0, np.random.normal(characteristics['base_leaf_width'], characteristics['base_leaf_width'] * 0.15))
        stem_height = max(0, np.random.normal(characteristics['base_stem_height'], characteristics['base_stem_height'] * 0.15))
        flower_size = max(0, np.random.normal(characteristics['base_flower_size'], characteristics['base_flower_size'] * 0.2 if characteristics['base_flower_size'] > 0 else 0.5))
        
        plants_data.append({
            'leaf_length_cm': round(leaf_length, 2),
            'leaf_width_cm': round(leaf_width, 2),
            'stem_height_cm': round(stem_height, 2),
            'flower_size_cm': round(flower_size, 2),
            'color': characteristics['color'],
            'growth_condition': characteristics['growth'],
            'species': plant_name
        })

df = pd.DataFrame(plants_data)
df.to_csv('data/plants.csv', index=False)
print(f"Создано {len(df)} записей")
print(f"Виды растений: {df['species'].unique()}")
print(f"\nПример данных:\n{df.head(10)}")