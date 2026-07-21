import pandas as pd
import numpy as np

np.random.seed(42)

rows = 1000
data = []

for i in range(rows):

    reef_id = f"Reef_{i+1}"

    ocean_temp = round(np.random.uniform(22, 34), 1)

    plastic_density = np.random.randint(0, 101)

    water_ph = round(np.random.uniform(7.7, 8.4), 2)

    dissolved_oxygen = round(np.random.uniform(3, 10), 1)

    coral_health = max(
        0,
        min(
            100,
            100
            - (ocean_temp - 26) * 6
            - plastic_density * 0.25
            + (water_ph - 8.1) * 20
            + dissolved_oxygen * 2
            + np.random.randint(-8, 9)
        )
    )

    coral_health = round(coral_health)

    fish_population = max(
        0,
        min(
            100,
            coral_health
            + np.random.randint(-15, 16)
        )
    )

    biodiversity = max(
        0,
        min(
            100,
            int(
                (coral_health * 0.6)
                + (fish_population * 0.4)
                + np.random.randint(-5, 6)
            )
        )
    )

    pollution = int(
        (plastic_density * 0.7)
        + ((34 - dissolved_oxygen) * 5)
    )

    pollution = max(0, min(100, pollution))

    score = (
        coral_health * 0.35
        + fish_population * 0.20
        + biodiversity * 0.20
        + dissolved_oxygen * 2
        + (8.4 - abs(8.1 - water_ph)) * 5
        - plastic_density * 0.25
        - (ocean_temp - 26) * 5
    )

    if score >= 70:
        risk = "Low"
    elif score >= 45:
        risk = "Medium"
    else:
        risk = "High"

    data.append([
        reef_id,
        ocean_temp,
        plastic_density,
        water_ph,
        dissolved_oxygen,
        coral_health,
        fish_population,
        biodiversity,
        pollution,
        risk
    ])

df = pd.DataFrame(
    data,
    columns=[
        "Reef_ID",
        "Ocean_Temperature",
        "Plastic_Density",
        "Water_pH",
        "Dissolved_Oxygen",
        "Coral_Health",
        "Fish_Population",
        "Biodiversity_Index",
        "Pollution_Level",
        "Risk_Level"
    ]
)

df.to_csv("data/marine_dataset.csv", index=False)

print("Dataset generated successfully!")