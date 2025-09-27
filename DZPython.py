"""..."""

"""
ГЕНЕРАТОРЫ СЛОВАРЕЙ!!!

Задача 1  — фильтрация активных пользователей

Из БД выгрузили список пользователей:

users = [
    {"id": 1, "name": "Ivan", "active": True},
    {"id": 2, "name": "Anna", "active": False},
    {"id": 3, "name": "Oleg", "active": True},
]
Нужно получить словарь, где ключом будет id пользователя,
а значением — его имя, но только для активных (active=True).

Ожидаемый результат:
{1: "Ivan", 3: "Oleg"}

"""
users = [
    {"id": 1, "name": "Ivan", "active": True},
    {"id": 2, "name": "Anna", "active": False},
    {"id": 3, "name": "Oleg", "active": True},
]


"""Без генератора"""
user ={}
for i in users:
    if i["active"]:
        user[i["id"]] = i["name"]
print(user)


"""" Через генератор"""

user = {i["id"]: i["name"] for i in users if i["active"]}
print(user)









"""
Задача 2 — подсчёт количества заказов по пользователям

Из БД пришли заказы в виде списка (user, order_id):

orders = [
    ("Ivan", 101),
    ("Anna", 102),
    ("Ivan", 103),
    ("Oleg", 104),
    ("Ivan", 105),
    ("Anna", 106),
]
Сформируй словарь, где ключ — имя пользователя, а значение — количество его заказов.

Ожидаемый результат:
{"Ivan": 3, "Anna": 2, "Oleg": 1}

"""

orders = [
    ("Ivan", 101),
    ("Anna", 102),
    ("Ivan", 103),
    ("Oleg", 104),
    ("Ivan", 105),
    ("Anna", 106),
]
ord = {}
for i, orde in orders:
    if i not in ord:
        ord[i] = 1
    else:
        ord[i] += 1
print(ord)

"""Не знаю как через генератор =("""






"""
Задача 3 — нормализация справочника

Из БД пришёл справочник товаров:

products = [
    {"id": 1, "name": " Молоко  ", "price": "120.00"},
    {"id": 2, "name": "Хлеб", "price": "55.5"},
    {"id": 3, "name": "Сок ", "price": "200"},
]

Нужно построить словарь вида:
{
  1: {"name": "Молоко", "price": 120.0},
  2: {"name": "Хлеб", "price": 55.5},
  3: {"name": "Сок", "price": 200.0},
}

- убираем пробелы у name,
- приводим цену к float.


"""

products = [
    {"id": 1, "name": " Молоко  ", "price": "120.00"},
    {"id": 2, "name": "Хлеб", "price": "55.5"},
    {"id": 3, "name": "Сок ", "price": "200"},
]


res = {}

for i in products:
    prod_id = i["id"]
    res[prod_id] = {
        "name" : i["name"].strip(),
        "price": float(i["price"])
    }
print(f" 1: {res[1]}\n 2: {res[2]}\n 3: {res[3]}")


"""Не придумал ничего лучше чем через f строки вывести =("""




# ____________________________________________________________________________________________________




"""ENUMERATE"""

"""
Задача 1 — проверка логов на ошибки

Из логов получен список сообщений:

logs = [
    "INFO: Система запущена",
    "WARNING: Память на пределе",
    "ERROR: Нет соединения с БД",
    "INFO: Запрос обработан",
]

Нужно найти все строки, где есть "ERROR", и вывести их номера + текст.

Строка 3: ERROR: Нет соединения с БД

"""

"""
"""
logs = [
    "INFO: Система запущена",
    "WARNING: Память на пределе",
    "ERROR: Нет соединения с БД",
    "INFO: Запрос обработан",
]
log = ""
counter = 0
for i in logs:
    if "ERROR" in i:
        log = i
    else:
        counter += 1
print(f"{counter}: {log}")


"""Не получилось без f строки"""



"""
Задача 2 — контроль KPI сотрудников

Список сотрудников и их продажи по месяцам:

sales = [
    ("Ivan", [1200, 800, 5000]),
    ("Anna", [300, 400, 700]),
    ("Oleg", [1000, 2000, 1500]),
]

Нужно вывести для каждого сотрудника:

Ivan — месяц 1: 1200, месяц 2: 800, месяц 3: 5000
Anna — месяц 1: 300, месяц 2: 400, месяц 3: 700
...



"""


sales = [
    ("Ivan", [1200, 800, 5000]),
    ("Anna", [300, 400, 700]),
    ("Oleg", [1000, 2000, 1500]),
]

for i, k in sales:
    sale = []
    for j, el in enumerate(k):
        sale.append(f"месяц {j+1}: {el}")
    sale_str = ", ".join(sale)
    print(f"{i} - {sale_str}")













# ____________________________________________________________________________________________________







"""
ГЕНЕРАТОРЫ СПИСКОВ !!!

Задача 1 — отбор клиентов с крупными заказами

У тебя есть список клиентов с их заказами:

clients = [
    {"name": "Ivan", "orders": [1200, 300, 1500]},
    {"name": "Anna", "orders": [200, 400]},
    {"name": "Oleg", "orders": [5000, 7000, 200]},
]


Сформируй список строк такого формата, только для заказов больше 1000.: 
-> "Клиент Ivan имеет заказ на 1500"

"""

clients = [
    {"name": "Ivan", "orders": [1200, 300, 1500]},
    {"name": "Anna", "orders": [200, 400]},
    {"name": "Oleg", "orders": [5000, 7000, 200]},
]
name = []
for el in clients:
    if max(el["orders"]) > 1000:
        name.append(el)
for i in name:
    print(f"Клиент {i["name"]} имеет заказ на {max(i["orders"])}")

"""Не мог додуматься 2 часа..."""




"""
Задача 2 - рабочая ситуация

У тебя есть список транзакций интернет-магазина. Каждая транзакция — словарь с информацией:

transactions = [
    {"id": 1, "user": "ivan", "amount": 1200, "status": "ok"},
    {"id": 2, "user": "maria", "amount": 300, "status": "fail"},
    {"id": 3, "user": "anna", "amount": 4500, "status": "ok"},
    {"id": 4, "user": "ivan", "amount": 200, "status": "ok"},
    {"id": 5, "user": "oleg", "amount": 7000, "status": "ok"},
]

Нужно получить список строк формата:
"Пользователь: <user>, сумма: <amount>"

Но только для транзакций:
 - у которых status == "ok",
 - и сумма > 1000.


Примерный результат:
[
    "Пользователь: ivan, сумма: 1200",
    "Пользователь: anna, сумма: 4500",
    "Пользователь: oleg, сумма: 7000"
]

"""

transactions = [
    {"id": 1, "user": "ivan", "amount": 1200, "status": "ok"},
    {"id": 2, "user": "maria", "amount": 300, "status": "fail"},
    {"id": 3, "user": "anna", "amount": 4500, "status": "ok"},
    {"id": 4, "user": "ivan", "amount": 200, "status": "ok"},
    {"id": 5, "user": "oleg", "amount": 7000, "status": "ok"},
]
name = []
for el in transactions:
    if el["amount"] > 1000 and el["status"] == "ok":
        name.append(el)
for i in name:
    print(f"Пользователь {i["user"]}, сумма: {i["amount"]}")

"""Зато это выполнили за 5 минут =)"""

"""
Задача 3  — отчёт по продажам

Дан список продаж, каждая запись — кортеж (id_товара, количество, сумма):

sales = [
    (101, 2, 500),
    (102, 5, 1200),
    (103, 1, 200),
    (104, 10, 8000),
]

Нужно составить список строк формата:
"Товар 102: продано 5 шт. на сумму 1200"

Условие: Только для товаров, где количество больше 2.

"""
sales = [
    (101, 2, 500),
    (102, 5, 1200),
    (103, 1, 200),
    (104, 10, 8000),
]
for i in sales:
    if i[1] > 2:
        print(f"Товар {i[0]}: продано {i[1]} шт. на сумму {i[2]}")











# ____________________________________________________________________________________________________


"""..."""

"""
Задача 1 — уникальные роли пользователей

Из БД пришли пользователи:

users = [
    {"id": 1, "name": "Ivan", "role": "manager"},
    {"id": 2, "name": "Anna", "role": "developer"},
    {"id": 3, "name": "Oleg", "role": "manager"},
    {"id": 4, "name": "Maria", "role": "tester"},
]

Нужно получить множество уникальных ролей.

Ожидаемый результат: {"manager", "developer", "tester"}

"""
users = [
    {"id": 1, "name": "Ivan", "role": "manager"},
    {"id": 2, "name": "Anna", "role": "developer"},
    {"id": 3, "name": "Oleg", "role": "manager"},
    {"id": 4, "name": "Maria", "role": "tester"},
]
user_list = set()
for el in users:
    if el["role"] not in user_list:
        user_list.add(el["role"])
print(user_list)





"""
Задача 2 — уникальные товары в заказах

Из БД выгрузка заказов (id_заказа, id_товара):

orders = [
    (101, "milk"),
    (102, "bread"),
    (103, "milk"),
    (104, "cheese"),
    (105, "bread"),
]

Нужно получить множество всех товаров, которые встречались хотя бы раз.

Ожидаемый результат: {"milk", "bread", "cheese"}

"""
orders = [
    (101, "milk"),
    (102, "bread"),
    (103, "milk"),
    (104, "cheese"),
    (105, "bread"),
]
order_list = set()
for el in orders:
    if el[1] not in order_list:
        order_list.add(el[1])
print(order_list)







"""
Задача 3 — уникальные домены e-mail сотрудников

emails = [
    "ivan.petrov@company.com",
    "anna.smirnova@company.com",
    "oleg@mail.ru",
    "maria@gmail.com",
    "test@mail.ru",
]

Нужно получить множество доменов (часть после @).

Ожидаемый результат: {"company.com", "mail.ru", "gmail.com"}




"""
emails = [
    "ivan.petrov@company.com",
    "anna.smirnova@company.com",
    "oleg@mail.ru",
    "maria@gmail.com",
    "test@mail.ru",
]
domain = [e.split("@")[1] for e in emails]
new_domain = []
for i in domain:
    if i not in new_domain:
        new_domain.append(i)
print(new_domain)







# ____________________________________________________________________________________________________





# tryexcept

"""
Ситуация 1 — список e-mail из БД

Собрать список e-mail пользователей, при этом у некоторых строк поле может отсутствовать.

rows = [
    {"id": 1, "email": "ivan@company.com"},
    {"id": 2},  # нет email
    {"id": 3, "email": "anna@mail.ru"},
]

cleaned = []
for row in rows:
    try:
        email = row["email"] -> вот тут упала бы программа, так как id:2 не имеет email. а мы не хотим чтоб она упала, хотим чтоб продолжила работу.
        cleaned.append(email)
    except KeyError:
        # логируем или игнорируем ошибку
        continue -> пропускаем как будто ничего и не было.

emails = [e for e in cleaned]  -> сгенерировали список emails

"""
rows = [
    {"id": 1, "email": "ivan@company.com"},
    {"id": 2},  # нет email
    {"id": 3, "email": "anna@mail.ru"},
]

cleaned = []
for row in rows:
    try:
        email = row["email"]
        cleaned.append(email)
    except KeyError:
        # логируем или игнорируем ошибку
        continue

emails = [e for e in cleaned]

print(emails)





"""
Ситуация 2 — словарь цен товаров

У некоторых строк цена может быть None или текстом "error".

rows = [
    {"id": 101, "price": "120.5"},
    {"id": 102, "price": None},
    {"id": 103, "price": "error"},
    {"id": 104, "price": "250"},
]

на выходе должно получиться у тебя: # {101: 120.5, 104: 250.0} 

пример сверху, поможет понять... Нам важно чтобы из-за пустых значений программа не падала.

"""
rows = [
    {"id": 101, "price": "120.5"},
    {"id": 102, "price": None},
    {"id": 103, "price": "error"},
    {"id": 104, "price": "250"},
]
result = {}
for el in rows:
    try:
        price_str = el["price"]
        if price_str is None:
            continue
        price = float(price_str)
        result[el["id"]] = price
    except (ValueError, TypeError):
        continue

print(result)






""""
Ситуация 3 — множество уникальных ролей

Из выгрузки собрать множество уникальных ролей, у некоторых строк поле может отсутствовать.

rows = [
    {"id": 1, "name": "Ivan", "role": "manager"},
    {"id": 2, "name": "Anna"},  # нет role
    {"id": 3, "name": "Oleg", "role": "developer"},
]

результат: # {'manager', 'developer'}

"""

rows = [
    {"id": 1, "name": "Ivan", "role": "manager"},
    {"id": 2, "name": "Anna"},  # нет role
    {"id": 3, "name": "Oleg", "role": "developer"},
]

roles = set()
for row in rows:
    try:
        role = row["role"]
        roles.add(role)
    except KeyError:
        continue
print(roles)




"""
Ситуация 3 — расчёт KPI по продажам (list comprehension)

в БД лежат продажи, но иногда amount записан строкой "error" или None. 
Нужно получить список текстовых отчётов для продаж больше 1000.

rows = [
    {"id": 1, "user": "Ivan", "amount": "1200"},
    {"id": 2, "user": "Anna", "amount": None},       # ошибка
    {"id": 3, "user": "Oleg", "amount": "error"},    # ошибка
    {"id": 4, "user": "Ivan", "amount": "5000"},
]

valid = []
for row in rows:
    try:
        amount = float(row["amount"])
        if amount <= 1000:
          ...
допиши код


reports = [f"Пользователь {user} продал на {amount}" for user, amount in valid]

# ['Пользователь Ivan продал на 1200.0', 'Пользователь Ivan продал на 5000.0']


"""

rows = [
    {"id": 1, "user": "Ivan", "amount": "1200"},
    {"id": 2, "user": "Anna", "amount": None},       # ошибка
    {"id": 3, "user": "Oleg", "amount": "error"},    # ошибка
    {"id": 4, "user": "Ivan", "amount": "5000"},
]

valid = []
for row in rows:
    try:
        amount = float(row["amount"])
        if amount <= 1000:
            valid.append((row["user"], amount))
    except (ValueError, TypeError):
        continue

reports = [f"Пользователь {user} продал на {amount}" for user, amount in valid]
print(reports)


