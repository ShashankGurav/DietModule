def recommend_meal(nutrition):

    protein = nutrition["protein"]
    carbs = nutrition["carbs"]
    fat = nutrition["fat"]

    suggestions = []

    if protein < 25:
        suggestions.append("Add a protein source like eggs, paneer, tofu, or grilled chicken.")

    if carbs > 100:
        suggestions.append("Reduce carb-heavy foods like rice or bread and add more vegetables.")

    if fat > 40:
        suggestions.append("Reduce fried foods and creamy curries.")

    if protein >= 25 and carbs <= 100 and fat <= 40:
        suggestions.append("This meal looks balanced. Consider adding salad or fruit for micronutrients.")

    return suggestions