from datetime import datetime

from application.salary import *
from application.db.people import *


def print_current_date() -> None:
    """Выводит текущую дату."""
    print(f"Текущая дата: {datetime.now().strftime('%d.%m.%Y')}")


if __name__ == '__main__':
    print_current_date()
    calculate_salary()
    get_employees()
