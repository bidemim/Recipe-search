# Function 1: read file and save contents in a list
def read_local_file(filename):
    recipe_details = []

    with open(filename) as file:
        for line in file:
            line = line.replace("\n", "")
            if line != "":
                recipe_details.append(line)

    return recipe_details

# Function 2: search for name of recipe
def search_by_name(filename: str, word: str):
    recipe_details = read_local_file(filename)

    recipe_name = []

    for i in recipe_details:
        if word.lower() in i.lower():
            recipe_name.append(i)
    
    return recipe_name


if __name__ == "__main__":
    print(read_local_file("recipes1.txt"))
    print(read_local_file("recipes2.txt"))

    found_recipes = search_by_name("recipes1.txt", "cake")
    print(found_recipes)