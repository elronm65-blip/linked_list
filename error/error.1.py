from pip._internal.utils import retry


#1
def calc_ratio(a, b):
    try:
        a = int(a)
        b = int(b)
        return a / b
    except ValueError:
        return "Error: Cannot convert to integer"
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Invalid input type"


#2
def get_total(stats, key, bonus):
    try:
        return stats[key] + int(bonus)
    except KeyError:
        return "Error: Key not found"
    except ValueError:
        return "Error: Bonus cannot be converted to number"
    except TypeError:
        return "Error: Invalid input (stats is likely None or data types don't match)"
    except Exception as e:
        return f"An unexpected error occurred: {e}"

#3
def pick_and_divide(items, index, div):
    try:
        return items[index] / div
    except IndexError:
        print("Error: Index out of range.")
        return None
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
        return None
    except TypeError:
        print("Error: Invalid input type (check index or division values).")
        return None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None

#4

def parse_pair(expr):
    try:
        left, right = expr.split(":")
        return int(left) + int(right)
    except (ValueError ,AttributeError):
        return   "bad"

#5
def parse_pair(expr):
    try:
        left, right = expr.split(":")
        return int(left) + int(right)

    except (ValueError, AttributeError):
        return "bad"

#6
def get_city(profile):
    try:
        return profile["address"]["city"].upper()
    except KeyError:
        print("שגיאה: מפתח חסר (address או city לא קיימים)")
        return "unknown"
    except TypeError:
        print("שגיאה: הערך אינו מהסוג הצפוי (למשל None במקום מחרוזת)")
        return "unknown"
    except AttributeError:
        print("שגיאה: הניסיון להפעיל .upper() נכשל כי הערך אינו מחרוזת")
        return "unknown"
    except Exception as e:
        print(f"שגיאה כללית לא צפויה: {e}")
        return "unknown"

#10

def power_from_dict(data):
    try:
        base = data["base"]
        exp = data["exp"]
        return base ** exp
    except (KeyError, TypeError):
        return None








