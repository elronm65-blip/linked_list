
from pathlib import Path

# תרגיל 1: שמירה (שימוש ב-w יוצר/דורס)
def save_recipe(name, text):
    with open(f"{name}.txt", "w") as f:
        f.write(text)

# תרגיל 2: קריאה
def read_recipe(filename):
    with open(filename, "r") as f:
        return f.read()

# תרגיל 3: הוספה (שימוש ב-a עבור append)
def add_step(filename, step):
    with open(filename, "a") as f:
        f.write("\n" + step)

# תרגיל 4: בדיקת תוכן
def has_content(filename):
    path = Path(filename)
    return path.exists() and path.stat().st_size > 0

# תרגיל 5: קריאת כותרת
def read_title(filename):
    with open(filename, "r") as f:
        return f.readline().strip()

# תרגיל 6: דריסה
def overwrite_recipe(filename, new_text):
    with open(filename, "w") as f:
        f.write(new_text)

# תרגיל 7: שימוש ב-with (זהה ל-1, זו הדרך המומלצת)
def save_recipe_with(name, text):
    with open(f"{name}.txt", "w") as f:
        f.write(text)

# תרגיל 8: שני חלקים
def save_two_part_recipe(filename, ingredients, steps):
    with open(filename, "w") as f:
        f.write(f"{ingredients}\n\n{steps}")

# תרגיל 9: העתקה
def backup_recipe(source, destination):
    content = read_recipe(source)
    with open(destination, "w") as f:
        f.write(content)

#10   להשלים

def found_file(file):
    p = Path(file)
    if p.exists():
        print("File found")
    else:
        print("not found")






#self learn: pathlib module

from pathlib import Path


p = Path("reports/january.txt")


print(f"Full path: {p.absolute()}")        # נתיב מלא (מהשורש)
print(f"File name: {p.name}")              # שם הקובץ עם הסיומת
print(f"File name without extension: {p.stem}") # רק השם (ללא הסיומת)
print(f"File extension: {p.suffix}")       # הסיומת בלבד
print(f"Parent folder: {p.parent}")        # התיקייה שמכילה את הקובץ




p = Path("reports/january.txt")

# Check if the file exists
if p.exists():
    print("File found")
else:
    print("File missing")




    # Define the folder
    data_folder = Path("data")

    # Iterate through all .txt files in the folder
    for file in data_folder.glob("*.txt"):
        print(file.name)

