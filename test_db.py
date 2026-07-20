import psycopg2
from config import DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD

def test_connection():
    """Проверяет подключение к БД и выводит данные"""
    try:
        # Подключаемся к БД
        conn = psycopg2.connect(
            host=DB_HOST,
            port=DB_PORT,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD
        )
        
        print("✅ Успешное подключение к базе данных!")
        
        # Создаем курсор
        cur = conn.cursor()
        
        # Проверяем таблицы
        cur.execute("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = 'public'
        """)
        tables = cur.fetchall()
        print(f"\n📊 Таблицы в БД:")
        for table in tables:
            print(f"  - {table[0]}")
        
        # Проверяем данные в users
        cur.execute("SELECT COUNT(*) FROM users")
        users_count = cur.fetchone()[0]
        print(f"\n👥 Количество пользователей: {users_count}")
        
        # Проверяем данные в orders
        cur.execute("SELECT COUNT(*) FROM orders")
        orders_count = cur.fetchone()[0]
        print(f"📦 Количество заказов: {orders_count}")
        
        # Показываем примеры данных
        print("\n📋 Примеры пользователей:")
        cur.execute("SELECT id, username, email FROM users LIMIT 3")
        users = cur.fetchall()
        for user in users:
            print(f"  ID: {user[0]}, Username: {user[1]}, Email: {user[2]}")
        
        print("\n📋 Примеры заказов:")
        cur.execute("""
            SELECT o.id, u.username, o.product_name, o.amount, o.status 
            FROM orders o 
            JOIN users u ON o.user_id = u.id 
            LIMIT 3
        """)
        orders = cur.fetchall()
        for order in orders:
            print(f"  ID: {order[0]}, User: {order[1]}, Product: {order[2]}, Amount: ${order[3]}, Status: {order[4]}")
        
        # Закрываем соединение
        cur.close()
        conn.close()
        
        print("\n✅ Тест подключения завершен успешно!")
        
    except psycopg2.Error as e:
        print(f"❌ Ошибка подключения к БД: {e}")
    except Exception as e:
        print(f"❌ Непредвиденная ошибка: {e}")

if __name__ == '__main__':
    test_connection()