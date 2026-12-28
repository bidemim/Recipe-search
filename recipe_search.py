# Function 1: read file and save contents in a list
def read_local_file(filename):
    recipe_details = []

    with open(filename) as file:
        for line in file:
            line = line.strip()
            if line != "":
                recipe_details.append(line)

    return recipe_details

# Function 2: search for name of recipe
def search_by_name(filename: str, word: str):
    recipe_details = read_local_file(filename)

    recipe_names = []
    for i in recipe_details:
        if i[0].isupper():
            recipe_names.append(i)
   
    present_words = []
    for j in recipe_names:
        if word.lower() in j.lower():
            present_words.append(j)        
    return present_words

# Function 3: search for recipe prep time
def search_by_time(filename: str, prep_time: int):
    recipe_details = read_local_file(filename)
 
    recipe_prep_items = {}
    results = []

    for i in recipe_details:
        if i.isdigit() == True:
            recipe_prep_items[recipe_details[recipe_details.index(i) - 1]] = int(i)
    print(recipe_prep_items)

    for k, v in recipe_prep_items.items():
        if v <= prep_time:
            results.append(f"{k}, preparation time {v} min")

    return results

# Function 4: search for ingredients in recipe and return recipe and prep time
def search_by_ingredient(filename: str, ingredient: str):
    recipe_details = read_local_file(filename)

    recipe_prep_items = {}
    results = []

    for i in recipe_details:
        if i.isdigit() == True:
            recipe_prep_items[recipe_details[recipe_details.index(i) - 1]] = int(i)
    print(recipe_prep_items)

    for k, v in recipe_prep_items.items():
        if v <= prep_time:
            results.append(f"{k}, preparation time in {v} min")

    return results


if __name__ == "__main__":
#    print(read_local_file("recipes1.txt"))
#    print(read_local_file("recipes2.txt"))
    found_recipes = search_by_name("recipes2.txt", "oat")
    #search_by_name("recipes1.txt", "cake")
    for recipe in found_recipes:
        print(recipe)
    print()
    found_recipes = search_by_time("recipes2.txt", 20)

    for recipe in found_recipes:
        print(recipe)