def load_orders_from_file(filename):
    try:
     with open(filename, "r") as from_file:
            str_lst = [x.strip() for x in from_file.readlines()]
            return str_lst
    except FileExistsError as e:
        print("Ошибка, неверный адрес файла: ", e)
        return [] 
    
def calculate_order_total(price, discount_price):
    result = round(price * (1 - discount_price), 2)
    return result

def get_discount_by_total(total):
    if total <= 0:
        return 0
    elif total > 10000:
        return 0.15
    elif total > 5000:
        return 0.1
    else:
        return 0.05
    
def process_orders(orders_date):
    list_with_orders_dicts = []

    for order in orders_date:
        order_lst = order.split(":")
        dct = {"order_id" : order_lst[0], "total" : 0, "status" : order_lst[2], "user" : order_lst[3]}

        try: 
            price = int(order_lst[1])
        except ValueError as e:
            print("Ошибка, неверный формат строки, попытка перевести строку в число: ", e)    
        
        discount = get_discount_by_total(price)

        total = calculate_order_total(price, discount)

        dct["total"] = total

        list_with_orders_dicts.append(dct)

    return list_with_orders_dicts    

def analyze_orders(process_orders):
    stats = {
        "total_orders": 0,
        "total_sum": 0,
        "by_status": {},
        "unique_users": set()
    }
    stats["total_orders"] = len(process_orders)
    stats["by_status"] = {"новый" : 0, "обработан" : 0}

    total = 0

    for orders in process_orders:
        total += orders["total"]

        if orders["status"] == "новый":
            stats["by_status"]["новый"] += 1
        else:
            stats["by_status"]["обработан"] += 1   
        stats["unique_users"].add(orders["user"])

    stats["total_sum"] = total
    stats["unique_users"] = list(stats["unique_users"])

    return stats


def process_order_file(input_file, output_file):
        orders_list = load_orders_from_file(input_file)
        processed_orders_dict = process_orders(orders_list)
        analized_orders = analyze_orders(processed_orders_dict)
        try:
          with open(output_file, "w") as output_to_file:
                total_orders = analized_orders["total_orders"]
                new_orders = analized_orders["by_status"]["новый"]
                processed_orders = analized_orders["by_status"]["обработан"]
                amount_of_uniquer_users = len(analized_orders["unique_users"])


                output_to_file.write(f'Обработано заказов: {total_orders}\n')
                output_to_file.write(f'Общая сумма: {analized_orders["total_sum"]} руб.\n')
                output_to_file.write(f'По статусам: новый: {new_orders}, обработан: {processed_orders}\n')
                output_to_file.write(f'Уникальных пользователей: {amount_of_uniquer_users}\n')
        except Exception as e:
            print("Ошибка при попытки записи в файл:", e)        

# Добавлю сюда комментарии, так как у меня нет никакх старых решений, я просто менял все в одной рабочей папке и отправлял на решение            