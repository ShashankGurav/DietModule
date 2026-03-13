def macro_distribution(protein,carbs,fat):

    protein_cal = protein * 4
    carb_cal = carbs * 4
    fat_cal = fat * 9

    total = protein_cal + carb_cal + fat_cal

    return {
        "protein_pct":protein_cal/total*100,
        "carb_pct":carb_cal/total*100,
        "fat_pct":fat_cal/total*100
    }