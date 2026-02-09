from datetime import datetime
from application.salary import *
from application.db.people import *

if __name__ == '__main__':
    # Выводим текущую дату
    current_date = datetime.now().strftime("%Y-%m-%d")
    print(f"Сегодня: {current_date}")

    # Вызываем функции (теперь они доступны напрямую)
    calculate_salary()
    get_employees()