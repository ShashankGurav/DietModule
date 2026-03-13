import json
import re

from vision.food_detector import detect_food
from nutrition.nutrition_calculator import calculate_nutrition
from analysis.macro_calculator import macro_distribution
from analysis.health_score import meal_score


# Food name normalization
food_alias = {
    "paneer curry": "paneer",
    "okra stir-fry": "okra",
    "crispy bread": "papad",
    "lentil soup": "dal"
}


def normalize_food_names(food_list):

    normalized = []

    for food in food_list:

        name = food["name"].lower().strip()

        if name in food_alias:
            name = food_alias[name]

        normalized.append({
            "name": name,
            "grams": food["grams"]
        })

    return normalized


image = input("Enter image path: ")

# Vision detection
result = detect_food(image)

content = result["choices"][0]["message"]["content"]

# Extract JSON from response
match = re.search(r"\{.*\}", content, re.DOTALL)

if not match:
    raise ValueError("No JSON detected in model response")

data = json.loads(match.group())

foods = data["foods"]

# Normalize food names
foods = normalize_food_names(foods)

print("\nDetected Foods:")
for f in foods:
    print(f"{f['name']} - {f['grams']}g")


# Nutrition calculation
nutrition = calculate_nutrition(foods)

# Macro calculation
macros = macro_distribution(
    nutrition["protein"],
    nutrition["carbs"],
    nutrition["fat"]
)

# Health score
score = meal_score(
    macros["protein_pct"],
    macros["carb_pct"],
    macros["fat_pct"]
)


print("\nNutrition Summary")
print("Calories:", nutrition["calories"], "kcal")
print("Protein:", nutrition["protein"], "g")
print("Carbs:", nutrition["carbs"], "g")
print("Fat:", nutrition["fat"], "g")

print("\nMacro Distribution")
print("Protein:", round(macros["protein_pct"], 1), "%")
print("Carbs:", round(macros["carb_pct"], 1), "%")
print("Fat:", round(macros["fat_pct"], 1), "%")

print("\nMeal Health Score:", score, "/100")