def meal_score(protein_pct,carb_pct,fat_pct):

    score = 100

    if fat_pct > 40:
        score -= 20

    if carb_pct > 65:
        score -= 10

    if protein_pct < 15:
        score -= 15

    return score