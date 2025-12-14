with open("recipes.txt", "r", encoding="utf-8") as f:
    lines = f.readlines()
    all_dishes = []
    current_dish = []
    end_dict = {}
    for line in lines:
        if line != "\n":
            current_dish.append(line.strip())
        else:
            all_dishes.append(current_dish)
            current_dish = []
    cook_book = {}
    for dish in all_dishes:
        cook_book[dish[0]] = []
    for dish in all_dishes:
        for ingredient_line in dish[2:]:
            parts = ingredient_line.split("|")
            name = parts[0].strip()
            quantity = int(parts[1])
            measure = parts[2].strip()
            ingredient_dict = {
                "ingredient_name": name,
                "quantity": quantity,
                "measure": measure
            }
            cook_book[dish[0]].append(ingredient_dict)


    def get_shop_list_by_dishes(dishes, person_count):
        shop_list = {}

        for dish in dishes:
            for ingredient in cook_book[dish]:
                name = ingredient['ingredient_name']
                measure = ingredient['measure']
                quantity = ingredient['quantity'] * person_count

                if name not in shop_list:
                    shop_list[name] = {
                        'measure': measure,
                        'quantity': quantity
                    }
                else:
                    shop_list[name]['quantity'] += quantity

        return shop_list