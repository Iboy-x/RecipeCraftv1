
# ==========================================================
#                       RECIPECRAFT
# ==========================================================


# -------------------- RECIPE DATABASE --------------------

recipes = {
    "D01": "brownies.txt",
    "D02": "chocolate_chip_cookies.txt",
    "D03": "gulab_jamun.txt",
    "M01": "chicken_biryani.txt",
    "D04": "pancakes.txt",
    "D05": "french_toast.txt",
    "M02": "vegetable_pasta.txt",
    "M03": "omelette.txt"
}


recipe_names = {
    "D01": "Brownies",
    "D02": "Chocolate Chip Cookies",
    "D03": "Gulab Jamun",
    "M01": "Chicken Biryani",
    "D04": "Pancakes",
    "D05": "French Toast",
    "M02": "Vegetable Pasta",
    "M03": "Omelette"
}


# Minimum percentage required to display a recipe
MATCH_THRESHOLD = 25


# -------------------- INGREDIENT EXTRACTION --------------------

def extract_ingredients(filename):

    ingredients = []
    inside_ingredients = False

    with open(filename, "r") as file:

        for line in file:

            line = line.strip()

            if "Ingredients:" in line:
                inside_ingredients = True
                continue

            if "----------" in line:
                inside_ingredients = False

            if inside_ingredients and line:
                ingredients.append(line.split())

    # Convert numerical quantities into integers

    for ingredient in ingredients:

        for i in range(len(ingredient)):

            if ingredient[i].isdigit():
                ingredient[i] = int(ingredient[i])

    return ingredients


# -------------------- SERVING SIZE MULTIPLIER --------------------

def multiply_ingredients(ingredients, servings):

    if servings > 1:

        for ingredient in ingredients:

            for i in range(len(ingredient)):

                if type(ingredient[i]) == int:
                    ingredient[i] = ingredient[i] * servings

    return ingredients


# -------------------- DISPLAY RECIPE --------------------

def display_recipe(filename, ingredients, servings):

    with open(filename, "r") as file:

        inside_ingredients = False

        for line in file:

            if "serving size:" in line.lower():

                print("Serving size:", servings)

            elif "Ingredients:" in line:

                print(line, end="")
                inside_ingredients = True

                for ingredient in ingredients:
                    print(*ingredient)

            elif "----------" in line:

                inside_ingredients = False
                print(line, end="")

            elif not inside_ingredients:

                print(line, end="")


# -------------------- DIETARY RESTRICTIONS --------------------

dietary_keywords = {

    "lactose intolerance": [
        "milk", "butter", "cream", "cheese", "yogurt", "yoghurt"
    ],

    "peanut allergy": [
        "peanut", "groundnut"
    ],

    "gluten allergy": [
        "flour", "wheat", "bread", "pasta", "barley",
        "rye", "couscous", "breadcrumbs"
    ]
}


# -------------------- INGREDIENT SUBSTITUTES --------------------

substitutes = {

    "milk": "oat milk or almond milk",
    "butter": "plant-based butter",
    "cream": "coconut cream",
    "cheese": "vegan cheese",
    "yogurt": "coconut yogurt",
    "yoghurt": "coconut yogurt",

    "peanut": "sunflower seed butter",
    "groundnut": "sunflower seeds",

    "flour": "gluten-free flour blend",
    "wheat": "gluten-free flour blend",
    "bread": "gluten-free bread",
    "pasta": "gluten-free pasta",
    "barley": "quinoa",
    "rye": "gluten-free oats",
    "couscous": "quinoa",
    "breadcrumbs": "gluten-free breadcrumbs"
}


# -------------------- GET DIETARY RESTRICTIONS --------------------

def get_dietary_restrictions():

    print("\nDo you have any dietary restrictions?")

    print(
        "1. Lactose intolerance",
        "2. Peanut allergy",
        "3. Gluten allergy",
        "0. No restrictions",
        sep="\n"
    )

    restriction_options = {
        "1": "lactose intolerance",
        "2": "peanut allergy",
        "3": "gluten allergy"
    }

    selected_restrictions = []

    choice = input("Enter your choice (e.g. 1,3): ")

    choices = choice.split(",")

    for item in choices:

        item = item.strip()

        if item in restriction_options:
            selected_restrictions.append(restriction_options[item])

    return selected_restrictions


# -------------------- SUGGEST SUBSTITUTES --------------------

def suggest_substitutes(ingredients, selected_restrictions):

    suggested_substitutes = []

    for ingredient in ingredients:

        ingredient_name = " ".join(
            str(item) for item in ingredient
        ).lower()

        for restriction in selected_restrictions:

            for keyword in dietary_keywords[restriction]:

                if keyword in ingredient_name:

                    suggested_substitutes.append([
                        ingredient_name,
                        substitutes[keyword]
                    ])

                    break

    print("\nDietary Restriction Results:")

    if len(suggested_substitutes) == 0:

        print("No matching ingredients found.")

    else:

        print("The following ingredients need attention:")

        for original, replacement in suggested_substitutes:

            print("- " + original + " --> Replace with: " + replacement)


# ==========================================================
#              NEW INGREDIENT RECOMMENDATION SYSTEM
# ==========================================================


# -------------------- GET USER INGREDIENTS --------------------

def get_user_ingredients():

    user_ingredients = []

    print("\nEnter up to 5 ingredients you currently have.")
    print("Leave an entry empty if you do not need all 5.")

    while len(user_ingredients) == 0:

        for i in range(5):

            ingredient = input(
                "Ingredient " + str(i + 1) + ": "
            )

            ingredient = ingredient.lower().strip()

            if ingredient != "":
                user_ingredients.append(ingredient)

        if len(user_ingredients) == 0:

            print("\nYou must enter at least one ingredient.")
            print("Please try again.\n")

    return user_ingredients


# -------------------- CLEAN INGREDIENT NAMES --------------------

def clean_ingredient_name(ingredient):

    measurement_words = [
        "cup", "cups",
        "tablespoon", "tablespoons",
        "teaspoon", "teaspoons",
        "tbsp", "tsp",
        "gram", "grams",
        "kg", "ml",
        "litre", "litres",
        "slice", "slices",
        "clove", "cloves"
    ]

    ingredient_words = []

    for item in ingredient:

        word = str(item).lower()

        # Remove quantities, including fractions

        if word.replace("/", "").replace(".", "").isdigit():
            continue

        # Remove measurement units

        if word in measurement_words:
            continue

        ingredient_words.append(word)

    return " ".join(ingredient_words)


# -------------------- NORMALIZE INGREDIENT WORDS --------------------

def normalize_word(word):

    if word.endswith("ies") and len(word) > 4:

        return word[:-3] + "y"

    elif word.endswith("oes") and len(word) > 4:

        return word[:-2]

    elif word.endswith("s") and not word.endswith("ss") and len(word) > 3:

        return word[:-1]

    return word


# -------------------- RECURSIVE INGREDIENT CHECK --------------------

def check_ingredients(recipe_ingredients, user_ingredients, index=0):

    # BASE CASE

    if index == len(recipe_ingredients):

        return [], []

    ingredient = recipe_ingredients[index]

    # Remove quantities and measurement units

    ingredient_name = clean_ingredient_name(ingredient)

    found = False

    # Check whether the user has this ingredient

    for user_ingredient in user_ingredients:

        user_words = [
            normalize_word(word)
            for word in user_ingredient.split()
        ]

        recipe_words = [
            normalize_word(word)
            for word in ingredient_name.split()
        ]

        # Match complete ingredient phrases or individual words

        if user_words == recipe_words:

            found = True
            break

        elif len(user_words) == 1 and user_words[0] in recipe_words:

            found = True
            break

    # RECURSIVE CALL

    matched, missing = check_ingredients(recipe_ingredients,user_ingredients,index + 1 )

    if found:

        matched.append(ingredient_name)

    else:

        missing.append(ingredient_name)

    return matched, missing


# -------------------- RECOMMEND RECIPES --------------------

def recommend_recipes(user_ingredients):

    recommendations = []

    for code in recipes:

        recipe_ingredients = extract_ingredients(recipes[code])

        matched, missing = check_ingredients(
            recipe_ingredients,
            user_ingredients
        )

        total = len(recipe_ingredients)

        if total > 0:

            match_percentage = (len(matched) / total) * 100

            # Only include recipes meeting the threshold

            if match_percentage >= MATCH_THRESHOLD:

                recommendations.append([
                    code,
                    matched,
                    missing,
                    match_percentage
                ])

    # Sort recipes by highest matching percentage

    for i in range(len(recommendations)):

        for j in range(i + 1, len(recommendations)):

            if recommendations[j][3] > recommendations[i][3]:

                temp = recommendations[i]

                recommendations[i] = recommendations[j]

                recommendations[j] = temp

    return recommendations


# -------------------- DISPLAY RECOMMENDATIONS --------------------

def display_recommendations(recommendations):

    print("\n========== RECOMMENDED RECIPES ==========")

    if len(recommendations) == 0:

        print(
            "No recipes matched the minimum",
            MATCH_THRESHOLD,
            "% requirement."
        )

        print("Try entering some different ingredients.")

        return

    for recipe in recommendations:

        code = recipe[0]
        matched = recipe[1]
        missing = recipe[2]
        percentage = recipe[3]

        print("\n" + recipe_names[code] + " [" + code + "]")

        print("Match:", round(percentage, 2), "%")

        print("Matching ingredients:")

        for ingredient in matched:
            print("-", ingredient)

        if len(missing) == 0:

            print("You have all the required ingredients!")

        else:

            print("Missing ingredients:")

            for ingredient in missing:
                print("-", ingredient)


# -------------------- DISPLAY ALL RECIPES --------------------

def display_all_recipes():

    print("\n========== AVAILABLE RECIPES ==========")

    for code in recipes:

        print(recipe_names[code] + " [" + code + "]")


# ==========================================================
#                   COOKING FUNCTION
# ==========================================================

def cook_recipe(food_code):

    servings = int(input("\nHow many people are you cooking for? "))

    ingredients = extract_ingredients(recipes[food_code])

    ingredients = multiply_ingredients(ingredients, servings)

    print("\n========== YOUR RECIPE ==========\n")

    display_recipe(recipes[food_code], ingredients, servings)

    selected_restrictions = get_dietary_restrictions()

    suggest_substitutes(ingredients, selected_restrictions)


# ==========================================================
#                     MAIN PROGRAM
# ==========================================================

print("\n========================================")
print("             RECIPECRAFT")
print("       YOUR PERSONAL RECIPE ASSISTANT :P ")
print("========================================")

print("\nWhat would you like to do?")

print("1. Browse all available recipes")
print("2. Find recipes using my ingredients")

choice = input("\nEnter your choice: ")


if choice == "1":

    display_all_recipes()

    food_code = input("\nEnter the recipe code you want: ").upper()

    if food_code in recipes:

        cook_recipe(food_code)

    else:

        print("Invalid recipe code.")


elif choice == "2":

    user_ingredients = get_user_ingredients()

    recommendations = recommend_recipes(user_ingredients)

    display_recommendations(recommendations)

    # Only ask for a recipe if recommendations exist

    if len(recommendations) > 0:

        food_code = input(
            "\nEnter the recipe code you want to cook: "
        ).upper()

        # Check whether the selected recipe was recommended

        recommended_codes = []

        for recipe in recommendations:
            recommended_codes.append(recipe[0])

        if food_code in recommended_codes:

            cook_recipe(food_code)

        else:

            print("Invalid choice. Please select a recommended recipe.")

else:

    print("Invalid choice. Please restart RecipeCraft.")


print("\nThank you for using RecipeCraft!")
