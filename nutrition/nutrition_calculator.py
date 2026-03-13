from nutrition.nutrition_db import get_food_nutrition


def calculate_nutrition(food_list):

    total_cal = 0
    total_pro = 0
    total_carb = 0
    total_fat = 0

    for food in food_list:

        name = food["name"].lower().strip()
        grams = food["grams"]

        data = get_food_nutrition(name)

        if data:

            total_cal += (data["cal"] * grams) / 100
            total_pro += (data["protein"] * grams) / 100
            total_carb += (data["carbs"] * grams) / 100
            total_fat += (data["fat"] * grams) / 100

        else:
            print(f"⚠ Nutrition data not found for: {name}")

    return {
        "calories": round(total_cal, 2),
        "protein": round(total_pro, 2),
        "carbs": round(total_carb, 2),
        "fat": round(total_fat, 2)
    }