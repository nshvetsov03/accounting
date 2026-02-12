from application.salary import calculate_salary
from application.db.people import get_employees
from datetime import datetime
import emoji
# для установки эмодзи напишите pip install emoji


if __name__ == '__main__':
    calculate_salary()
    print('-' * 20)
    get_employees()
    print(f'сегодня у нас {datetime.now()}')
    print(emoji.emojize('Python is :thumbs_up:'))
    print(emoji.emojize('I Love Python:sparkling_heart:'))