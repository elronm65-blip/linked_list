def safe_div(a, b):
    try:

        result = a / b
        return result, "ok"
    except ZeroDivisionError:

        return None, "used_default"

print(safe_div(10, 2))
print(safe_div(10, 0))


#2
def get_item(items, i):
    try:
        return items[i]
    except IndexError:
        if not items:
            return None
        return items[-1]
#3
def normalize_name(name):
    try:
        return name.strip().title()
    except AttributeError:

        return "Unknown"


print(normalize_name(None))
print(normalize_name("  elron "))

#4
def calc_score(stats):
    kills = stats.get("kills", 0)
    assists = stats.get("assists", 0)
    deaths = stats.get("deaths", 0)

    return kills * 10 + assists * 5 - deaths * 3



print(calc_score({"kills": 2, "deaths": 1}))



#5

def area(spec):
    try:
        w,h = spec.split(":")
        return int(w) * int(h)
    except ValueError:
        try:
            w,h = spec.split("-")
            return  int(w) * int(h)
        except ValueError:
            return 0

#6

def binary_to_int(bits):
    try:
        return int(bits, 2)
    except ValueError:
        try:
            clean_bits = bits.replace(" ", "")
            return int(clean_bits, 2)
        except ValueError:

            return None

#7
def avg(nums):
  clean_nums = []
  for num in nums:
      try:
        num = float(num)
        clean_nums.append(num)
      except  (ValueError, TypeError):
        continue
  if len(clean_nums) > 0:
      return  sum(clean_nums) / len(clean_nums)

#8
def get_city(user):
    try:
        return user["profile"]["address"]["city"].upper()
    except Exception:
        return  "NO -CITY"



#9

def withdraw(balance, amount_text):
    try:
        amount = int(amount_text)
        if amount > balance:
            return balance
        return balance - amount
    except  (ValueError, TypeError):
        return balance





#10

def pick_code(codes, idx):
    if len(codes) < 1:
        return  None
    try:
        return codes[idx]
    except  IndexError:
        new_index = idx % len(codes)
        return codes[new_index]



