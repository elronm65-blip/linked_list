import csv

def popular_store(filename):
    with open(filename ,"r") as f:
        rows = csv.DictReader(f)
        dictionsary ={}
        for row in rows:
            q =int(row["quantity"])
            store =row["store_name"]
            if store in  dictionsary:
                dictionsary[store] += q
            else:
                dictionsary[store] =q
        max_q = 0
        best_store = None
        for store, quantity in dictionsary.items():
            if quantity > max_q:
                max_q = quantity
                best_store =store
        print(best_store , max_q)

#most_items("store_data.csv")
#def add_row(f,):
#   pass
    row = {
 #       ""
    }



popular_store("store_data.csv")




