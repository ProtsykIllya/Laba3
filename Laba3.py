ADMIN_PASSWORD = "050110"

products = [
    {"id": 1, "name": "Шоколад", "price": 45.50, "stock": 20},
    {"id": 2, "name": "Кава", "price": 189.99, "stock": 8},
    {"id": 3, "name": "Навушники", "price": 799.00, "stock": 5},
    {"id": 4, "name": "Powerbank", "price": 650.00, "stock": 3},
    {"id": 5, "name": "Футболка", "price": 299.90, "stock": 12},
    {"id": 6, "name": "Кепка", "price": 150.00, "stock": 2}
]

cart = []

format_price = lambda price: f"{price:.2f}грн"
calculate_sum = lambda product, quantity: product["price"] * quantity


def read_number(message):
    try:
        return int(input(message))
    except ValueError:
        print("Потрібно ввести ціле число!")
        return 0


def find_product(product_id):
    for product in products:
        if product["id"] == product_id:
            return product
    return None


def show_catalog():
    print("\n=== КАТАЛОГ ТОВАРІВ ===")

    for product in products:
        if product["stock"] > 0:
            print(
                f'{product["id"]}. {product["name"]} | '
                f'{format_price(product["price"])} | '
                f'Залишок: {product["stock"]} шт.'
            )


def add_to_cart():
    show_catalog()

    product_id = read_number("\nВведіть ID товару: ")
    product = find_product(product_id)

    if product is None:
        print("Товар не знайдено!")
        return

    quantity = read_number("Введіть кількість: ")

    if quantity <= 0:
        print("Кількість повинна бути більшою за 0!")
        return

    cart_quantity = 0

    for item in cart:
        if item["id"] == product_id:
            cart_quantity = item["quantity"]

    if cart_quantity + quantity > product["stock"]:
        print("Недостатньо товару на складі!")
        return

    found = False

    for item in cart:
        if item["id"] == product_id:
            item["quantity"] += quantity
            found = True
            break

    if not found:
        cart.append({
            "id": product["id"],
            "name": product["name"],
            "price": product["price"],
            "quantity": quantity
        })

    print("Товар додано в кошик!")


def show_cart():
    print("\n=== КОШИК ===")

    if len(cart) == 0:
        print("Кошик порожній!")
        return

    total = 0

    for item in cart:
        price = calculate_sum(item, item["quantity"])
        total += price

        print(
            f'{item["name"]} | '
            f'{item["quantity"]} шт. | '
            f'{format_price(price)}'
        )

    print(f"Разом: {format_price(total)}")


def remove_from_cart():
    show_cart()

    if len(cart) == 0:
        return

    product_id = read_number("\nВведіть ID товару: ")

    for item in cart:
        if item["id"] == product_id:
            cart.remove(item)
            print("Товар видалено з кошика!")
            return

    print("Такого товару немає в кошику!")


def checkout():
    if len(cart) == 0:
        print("Кошик порожній!")
        return

    show_cart()

    answer = input("\nПідтвердити покупку? (так/ні): ")

    if answer.lower() != "так":
        print("Покупку скасовано!")
        return

    for item in cart:
        product = find_product(item["id"])

        if product is None or product["stock"] < item["quantity"]:
            print("Недостатньо товару на складі!")
            return

    total = 0

    for item in cart:
        product = find_product(item["id"])
        product["stock"] -= item["quantity"]
        total += calculate_sum(item, item["quantity"])

    print("\nПокупку успішно здійснено!")
    print(f"До сплати: {format_price(total)}")

    cart.clear()


def customer_menu():
    while True:
        print("\n=== МЕНЮ ПОКУПЦЯ ===")
        print("1. Переглянути каталог")
        print("2. Додати товар у кошик")
        print("3. Переглянути кошик")
        print("4. Видалити товар із кошика")
        print("5. Купити товари")
        print("0. Вийти")

        choice = input("Ваш вибір: ")

        if choice == "1":
            show_catalog()
        elif choice == "2":
            add_to_cart()
        elif choice == "3":
            show_cart()
        elif choice == "4":
            remove_from_cart()
        elif choice == "5":
            checkout()
        elif choice == "0":
            break
        else:
            print("Невірний пункт меню!")


def show_stock():
    print("\n=== ЗАЛИШКИ НА СКЛАДІ ===")

    for product in products:
        print(
            f'{product["name"]} | '
            f'{product["stock"]} шт.'
        )


def admin_menu():
    while True:
        print("\n=== МЕНЮ АДМІНІСТРАТОРА ===")
        print("1. Переглянути залишки")
        print("0. Вийти")

        choice = input("Ваш вибір: ")

        if choice == "1":
            show_stock()
        elif choice == "0":
            break
        else:
            print("Невірний пункт меню!")


def admin_login():
    password = input("Введіть пароль адміністратора: ")

    if password == ADMIN_PASSWORD:
        print("Вхід успішний!")
        admin_menu()
    else:
        print("Неправильний пароль!")


def main():
    while True:
        print("\n=== МІНІ-МАГАЗИН ===")
        print("1. Увійти як покупець")
        print("2. Увійти як адміністратор")
        print("0. Вихід")

        choice = input("Ваш вибір: ")

        if choice == "1":
            customer_menu()
        elif choice == "2":
            admin_login()
        elif choice == "0":
            print("До побачення!")
            break
        else:
            print("Невірний пункт меню!")


if __name__ == "__main__":
    main()
