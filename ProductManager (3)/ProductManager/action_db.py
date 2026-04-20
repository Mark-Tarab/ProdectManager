from models import Product
import sqlite3

# отримання
def get_all_products():
    return Product.select()


def get_product_by_category(category: str):
    return Product.select().where(Product.category == category)


def get_all_categories():
    return Product.select(Product.category).distinct().order_by(Product.category)


def product_exist(name) -> bool:
    return Product.select().where(Product.name == name).exists()


# додавання
def add_product(name: str, price: float, category: str):
    Product.create(name=name, price=price, category=category)


# видалення
def delete_product_by_name(product_name):
    try:
        conn = sqlite3.connect('db.sqlite')
        cursor = conn.cursor()
        cursor.execute("DELETE FROM products WHERE name = ?", (product_name,))
        conn.commit()
        conn.close()
        return True
    except sqlite3.Error as e:
        print(f"Помилка при видаленні: {e}")
        return False