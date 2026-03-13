FOOD_DETECTION_PROMPT = """
Analyze this meal image.

Identify ONLY the main food items.

Ignore garnish, onions, tomatoes, chilies.

Estimate portion size in grams.

Return JSON format:

{
 "foods":[
  {"name":"rice","grams":200},
  {"name":"dal","grams":150}
 ]
}
"""