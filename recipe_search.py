# Function 1: read file and save contents in a list
def read_local_file(filename):
    recipe_details = []

    with open(filename) as file:
        for line in file:
            line = line.replace("\n", "")
            recipe_details.append(line)

    return recipe_details

if __name__ == "__main__":
    print(read_local_file("recipes1.txt"))
    print(read_local_file("recipes2.txt"))