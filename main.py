
# ==========================================================
#                       RECIPECRAFT
# ==========================================================

# This dictionary connects each recipe code to its text file.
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

# This dictionary stores the actual names of our recipes.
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

# A recipe must match at least 25% of its ingredients to appear.
MATCH_THRESHOLD = 25


# -------------------- INGREDIENT EXTRACTION --------------------

def extract_ingredients(filename):

    ingredients = []
    inside_ingredients = False

    # Open the recipe file and read it line by line.
    with open(filename, "r") as file:

        for line in file:

            line = line.strip()

            # Start collecting ingredients after this heading.
            if "Ingredients:" in line:
                inside_ingredients = True
                continue

            # Stop collecting ingredients at the separator.
            if "----------" in line:
                inside_ingredients = False

            # Split each ingredient into separate words.
            if inside_ingredients and line:
                ingredients.append(line.split())

    # Convert quantities like "2" into integers.
    # This allows us to multiply them when changing servings.
    for ingredient in ingredients:

        for i in range(len(ingredient)):

            if ingredient[i].isdigit():
                ingredient[i] = int(ingredient[i])

    return ingredients


# -------------------- SERVING SIZE MULTIPLIER --------------------

def multiply_ingredients(ingredients, servings):

    # Only multiply quantities when cooking for more than one person.
    if servings > 1:

        for ingredient in ingredients:

            for i in range(len(ingredient)):

                # Only numbers are multiplied, not ingredient names.
                if type(ingredient[i]) == int:
                    ingredient[i] = ingredient[i] * servings

    return ingredients


# -------------------- DISPLAY RECIPE --------------------

def display_recipe(filename, ingredients, servings):

    # Read the original file to display its cooking instructions.
    with open(filename, "r") as file:

        inside_ingredients = False

        for line in file:

            # Show the updated serving size.
            if "serving size:" in line.lower():

                print("Serving size:", servings)

            elif "Ingredients:" in line:

                print(line, end="")
                inside_ingredients = True

                # Display the updated ingredients instead of the original ones.
                for ingredient in ingredients:
                    print(*ingredient)

            elif "----------" in line:

                inside_ingredients = False
                print(line, end="")

            # Print the remaining parts of the recipe, including instructions.
            elif not inside_ingredients:

                print(line, end="")


# -------------------- DIETARY RESTRICTIONS --------------------

# These keywords help us identify ingredients linked to restrictions.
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

# Each keyword has a suggested alternative ingredient.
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

    # Connect each menu choice to its restriction.
    restriction_options = {
        "1": "lactose intolerance",
        "2": "peanut allergy",
        "3": "gluten allergy"
    }

    selected_restrictions = []

    choice = input("Enter your choice (e.g. 1,3): ")

    # Split the input so users can select more than one restriction.
    choices = choice.split(",")

    for item in choices:

        item = item.strip()

        if item in restriction_options:
            selected_restrictions.append(restriction_options[item])

    return selected_restrictions


# -------------------- SUGGEST SUBSTITUTES --------------------

def suggest_substitutes(ingredients, selected_restrictions):

    suggested_substitutes = []

    # Check every recipe ingredient against the selected restrictions.
    for ingredient in ingredients:

        ingredient_name = " ".join(
            str(item) for item in ingredient
        ).lower()

        for restriction in selected_restrictions:

            for keyword in dietary_keywords[restriction]:

                if keyword in ingredient_name:

                    # Store the original ingredient and its alternative.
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
#              INGREDIENT RECOMMENDATION SYSTEM
# ==========================================================


# -------------------- GET USER INGREDIENTS --------------------

def get_user_ingredients():

    user_ingredients = []

    print("\nEnter up to 5 ingredients you currently have.")
    print("Leave an entry empty if you do not need all 5.")

    # Keep asking until the user enters at least one ingredient.
    while len(user_ingredients) == 0:

        for i in range(5):

            ingredient = input(
                "Ingredient " + str(i + 1) + ": "
            )

            # Remove extra spaces and make everything lowercase.
            ingredient = ingredient.lower().strip()

            # Ignore empty entries.
            if ingredient != "":
                user_ingredients.append(ingredient)

        # Do not allow an empty list to reach the recommendation system.
        if len(user_ingredients) == 0:

            print("\nYou must enter at least one ingredient.")
            print("Please try again.\n")

    return user_ingredients


# -------------------- CLEAN INGREDIENT NAMES --------------------

def clean_ingredient_name(ingredient):

    # These words describe measurements, not actual ingredients.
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

        # Remove quantities such as 2, 1/2 and 0.5.
        if word.replace("/", "").replace(".", "").isdigit():
            continue

        # Remove measurement units from the ingredient.
        if word in measurement_words:
            continue

        ingredient_words.append(word)

    # Return the ingredient name without its quantity or measurement.
    return " ".join(ingredient_words)


# -------------------- NORMALIZE INGREDIENT WORDS --------------------

def normalize_word(word):

    # Convert common plural endings into singular forms.
    if word.endswith("ies") and len(word) > 4:

        return word[:-3] + "y"

    elif word.endswith("oes") and len(word) > 4:

        return word[:-2]

    elif word.endswith("s") and not word.endswith("ss") and len(word) > 3:

        return word[:-1]

    return word


# -------------------- RECURSIVE INGREDIENT CHECK --------------------

def check_ingredients(recipe_ingredients, user_ingredients, index=0):

    # BASE CASE:
    # Stop when we have checked every ingredient in the recipe.
    if index == len(recipe_ingredients):

        return [], []

    # Get the ingredient at the current position.
    ingredient = recipe_ingredients[index]

    # Remove quantities and measurement units before comparing.
    ingredient_name = clean_ingredient_name(ingredient)

    found = False

    # Check whether the user has this ingredient.
    for user_ingredient in user_ingredients:

        # Normalize both sides so singular and plural forms can match.
        user_words = [
            normalize_word(word)
            for word in user_ingredient.split()
        ]

        recipe_words = [
            normalize_word(word)
            for word in ingredient_name.split()
        ]

        # Match the complete phrase or a single ingredient word.
        if user_words == recipe_words:

            found = True
            break

        elif len(user_words) == 1 and user_words[0] in recipe_words:

            found = True
            break

    # RECURSIVE CALL:
    # Check the next ingredient by increasing the index.
    matched, missing = check_ingredients(
        recipe_ingredients,
        user_ingredients,
        index + 1
    )

    # Add the current ingredient to the correct list.
    if found:

        matched.append(ingredient_name)

    else:

        missing.append(ingredient_name)

    return matched, missing


# -------------------- RECOMMEND RECIPES --------------------

def recommend_recipes(user_ingredients):

    recommendations = []

    # Check every recipe in our recipe dictionary.
    for code in recipes:

        recipe_ingredients = extract_ingredients(recipes[code])

        # Use recursion to separate available and missing ingredients.
        matched, missing = check_ingredients(
            recipe_ingredients,
            user_ingredients
        )

        total = len(recipe_ingredients)

        if total > 0:

            # Calculate the percentage of ingredients the user has.
            match_percentage = (len(matched) / total) * 100

            # Only keep recipes that meet the minimum threshold.
            if match_percentage >= MATCH_THRESHOLD:

                recommendations.append([
                    code,
                    matched,
                    missing,
                    match_percentage
                ])

    # Sort recommendations from highest to lowest match percentage.
    for i in range(len(recommendations)):

        for j in range(i + 1, len(recommendations)):

            if recommendations[j][3] > recommendations[i][3]:

                # Swap the two recipes when the later one has a higher score.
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

    # Display each recipe that passed the threshold.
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

    # Show every recipe and its code.
    for code in recipes:

        print(recipe_names[code] + " [" + code + "]")


# ==========================================================
#                     COOKING FUNCTION
# ==========================================================

def cook_recipe(food_code):

    servings = int(input("\nHow many people are you cooking for? "))

    # Get the ingredients from the selected recipe file.
    ingredients = extract_ingredients(recipes[food_code])

    # Adjust ingredient quantities for the chosen servings.
    ingredients = multiply_ingredients(ingredients, servings)

    print("\n========== YOUR RECIPE ==========\n")

    # Display the updated recipe and its instructions.
    display_recipe(recipes[food_code], ingredients, servings)

    # Ask about restrictions and suggest alternatives.
    selected_restrictions = get_dietary_restrictions()

    suggest_substitutes(ingredients, selected_restrictions)


# ==========================================================
#                       MAIN PROGRAM
# ==========================================================

print("\n========================================")
print("             RECIPECRAFT")
print("       YOUR PERSONAL RECIPE ASSISTANT :P ")
print("========================================")

print("\nWhat would you like to do?")

print("1. Browse all available recipes")
print("2. Find recipes using my ingredients")

choice = input("\nEnter your choice: ")


# OPTION 1: Browse the complete recipe collection.
if choice == "1":

    display_all_recipes()

    food_code = input("\nEnter the recipe code you want: ").upper()

    # Check whether the entered code exists.
    if food_code in recipes:

        cook_recipe(food_code)

    else:

        print("Invalid recipe code.")


# OPTION 2: Find recipes using the ingredients the user has.
elif choice == "2":

    user_ingredients = get_user_ingredients()

    # Generate recommendations based on the entered ingredients.
    recommendations = recommend_recipes(user_ingredients)

    display_recommendations(recommendations)

    # Only ask the user to choose a recipe if results were found.
    if len(recommendations) > 0:

        food_code = input(
            "\nEnter the recipe code you want to cook: "
        ).upper()

        # Make a list containing only the recommended recipe codes.
        recommended_codes = []

        for recipe in recommendations:
            recommended_codes.append(recipe[0])

        # The user can only select a recipe from the recommendations.
        if food_code in recommended_codes:

            cook_recipe(food_code)

        else:

            print("Invalid choice. Please select a recommended recipe.")


# Handle menu choices other than 1 and 2.
else:

    print("Invalid choice. Please restart RecipeCraft.")


print("\nThank you for using RecipeCraft!")
