import json
import re

from vision.food_detector import detect_food
from nutrition.nutrition_calculator import calculate_nutrition
from analysis.macro_calculator import macro_distribution
from analysis.health_score import meal_score
from analysis.meal_recommendation import recommend_meal


# Food name normalization mapping
food_alias = {
    "paneer curry": "paneer",
    "okra stir-fry": "bhindi",
    "okra": "bhindi",
    "crispy bread": "papad",
    "lentil soup": "dal"
}


def normalize_food_names(food_list):

    normalized = []

    for food in food_list:

        name = food["name"].lower().strip()

        # map aliases
        if name in food_alias:
            name = food_alias[name]

        normalized.append({
            "name": name,
            "grams": food["grams"]
        })

    return normalized


# ---------- USER INPUT ----------
image = input("Enter image path: ").strip()


# ---------- VISION DETECTION ----------
result = detect_food(image)

try:
    content = result["choices"][0]["message"]["content"]
except Exception:
    raise ValueError("Unexpected API response from vision model")


# ---------- EXTRACT JSON ----------
match = re.search(r"\{.*\}", content, re.DOTALL)

if not match:
    raise ValueError("No JSON detected in model response")

data = json.loads(match.group())

foods = data["foods"]


# ---------- NORMALIZE FOOD NAMES ----------
foods = normalize_food_names(foods)


print("\nDetected Foods:")
for f in foods:
    print(f"• {f['name']} - {f['grams']} g")


# ---------- NUTRITION CALCULATION ----------
nutrition = calculate_nutrition(foods)


# ---------- MACRO CALCULATION ----------
macros = macro_distribution(
    nutrition["protein"],
    nutrition["carbs"],
    nutrition["fat"]
)


# ---------- HEALTH SCORE ----------
score = meal_score(
    macros["protein_pct"],
    macros["carb_pct"],
    macros["fat_pct"]
)


# ---------- MEAL RECOMMENDATION ----------
suggestions = recommend_meal(nutrition)


# ---------- OUTPUT ----------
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


print("\nRecommendations:")
for r in suggestions:
    print("-", r)