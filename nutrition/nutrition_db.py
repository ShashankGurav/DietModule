import json
import os

# Path to dataset
DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "nutrition_data.json")

# Load nutrition database
with open(DATA_PATH, "r") as f:
    nutrition_db = json.load(f)


def get_food_nutrition(food_name):
    """
    Returns nutrition data per 100g for a given food
    """

    food_name = food_name.lower().strip()

    if food_name in nutrition_db:
        return nutrition_db[food_name]

    return None


def list_supported_foods():
    """
    Returns all foods available in the database
    """

    return list(nutrition_db.keys())