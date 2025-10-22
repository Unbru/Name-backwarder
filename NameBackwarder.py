# italian code bruh (because its spaghetti)
def backwards_name(name):
    name = name.split(" ")
    # this for if name is two words
    if len(name) - 1 > 0:
        name_list = name
        name = str(name)
        name1 = name_list[0]
        name2 = name_list[1]
        name1 = name1[::-1]
        name1 = name1.lower()
        name1 = name1.capitalize()
        name2 = name2[::-1]
        name2 = name2.lower()
        name2 = name2.capitalize()
        print(f"{name1} {name2}")
    # this for if the name is one word
    if len(name) - 1 == 0:
        name = str(name)
        name = name.replace("'", "")
        name = name.replace("[", "")
        name = name.replace("]", "")
        name = name[::-1]
        name = name.lower()
        name = name.capitalize()
        print(name)

# question to get name
answer = input("Name?: ")
answer = str(answer)

print("\n")

# domain expansion, infinite function
backwards_name(answer)