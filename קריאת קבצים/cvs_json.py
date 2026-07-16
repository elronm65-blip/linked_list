import csv


def save_roster_to_csv(filename, players):
    # דרישה 2: הגדרנו מראש מהם שמות המפתחות (העמודות)
    fields = ['name', 'position']

    # דרישה 1 + 5: פותחים את הקובץ ומשתמשים במודול csv
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        # כאן אנחנו יוצרים את ה"כותב" שיודע לעבוד עם מילונים
        writer = csv.DictWriter(csvfile, fieldnames=fields)

        # דרישה 3: כותבים את שורת הכותרת (name,position)
        writer.writeheader()

        # דרישה 4: כותבים את כל הנתונים של השחקנים (לולאה פנימית של הפונקציה)
        writer.writerows(players)

# לשימוש בפונקציה  דוגמא
players = [
    {"name": "Alice", "position": "forward"},
    {"name": "Bob", "position": "goalkeeper"}
]

save_roster_to_csv("roster.csv", players)
print("הקובץ נשמר בהצלחה.")


#2


def count_players_in_csv(filename):
   with open(filename ,"r", newline= '' , encoding='utf-8' ) as csvfile:
        # שימוש ב-reader רגיל כדי לעבור על השורות
        reader = csv.reader(csvfile)

        # דילוג על שורת הכותרת (השורה הראשונה)
        next(reader)

        # ספירת השורות שנותרו
        count = 0
        for row in reader:
            count += 1

        return count

# בדיקה:
total = count_players_in_csv("roster.csv")
print(f"מספר השחקנים בקובץ הוא: {total}")



#3
def count_players_in_position(filename , position):
    with open(filename, "r", newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        players = []
        for row in reader:
            if row['position'] == position:
                players.append(row['name'])
        return players

#4

def add_player(filename, new_player_dict):
    with open(filename, "a", newline='', encoding='utf-8') as csvfile:
        fieldnames = ['name', 'position']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writerow(new_player_dict)

# דוגמה להרצה:
new_player = {"name": "Dave", "position": "defender"}
add_player("roster.csv", new_player)

#5
def max_goal(filename):
    with open(filename, "r", newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        best_player = ''
        goals = 0
        for row in reader:
            current_goals = int(row['goals'])
            if current_goals > goals:
                goals = current_goals
                best_player = row['name']
        return     best_player

#6

def Average_Goals(filename):
    with open(filename, "r", newline='', encoding='utf-8') as csvfile:
        reader = csv.DictReader(csvfile)
        sum_goals = 0
        sum_players = 0
        for row in reader:
            sum_players += 1
            int_goal = int(row['goals'])
            sum_goals += int_goal
        if sum_players == 0:
            return 0.0
        avrage =   sum_goals / sum_players

        return round(avrage ,2)

#7

import json

def save_game_result(filename, result):
    with open(filename, "w", encoding='utf-8') as jsonfile:
        json.dump(result, jsonfile, indent=2)
        # 1. מגדירים את הנתונים במילון
my_game = {"home_team": "Lions", "away_team": "Tigers", "score": "3-1"}

    # 2. קוראים לפונקציה ושולחים לה את שם הקובץ ואת המילון
save_game_result("game.json", my_game)

#8
import json
def format_jason(filename):
    with open(filename, "r", encoding='utf-8') as jsonfile:

        new_py_file =json.load(jsonfile)

        return  new_py_file



#9

