from pathlib import Path
import re



def get_cats_info(path):
    cats = []
    try:
        with open(path, "r") as fh:
            for line in fh:
                id, name, age = line.strip().split(",")
                age = int(age)
                cats.append({"id": id, "name": name, "age": age})
    except (FileNotFoundError, ValueError) as error:
        print(type(error))
        print(error)            
    return cats
    

cats_info = get_cats_info("cats_file.txt")
print(cats_info)
