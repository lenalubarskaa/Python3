import random
import time
from datetime import datetime

NAME = "Скай"
OPERATOR = "SkyMobile"
DELAY = 0.03

GREETINGS = {
    "бадьорий": ["Привіт! Ласкаво просимо до SkyMobile!", "Вітаю! Чим можу допомогти?"],
    "спокійний": ["Привіт. Я ваш оператор SkyMobile.", "Добрий день! Я вас слухаю."],
    "веселий": ["Хей-хей! Радий вас бачити!", "Привіт! Готові до вигідних пропозицій?"],
}

JOKES = [
    "Чому телефон не ходить до школи? Бо він і так розумний!",
    "Що робить телефон, коли йому сумно? Дзвонить друзям!",
    "Чому інтернет ніколи не спізнюється? Бо він завжди на зв'язку!",
]

QUOTES = [
    "SkyMobile — завжди на зв'язку!",
    "Залишайся на зв'язку з тими, хто важливий.",
    "Нові можливості починаються з одного дзвінка.",
]

PROMOTIONS = [
    "Акція «Подвійний інтернет» — отримай удвічі більше гігабайтів!",
    "Акція «Друг поруч» — запроси друга та отримай 50 грн!",
    "Акція «Щасливі вихідні» — безкоштовні дзвінки у вихідні!",
]

TARIFFS = [
    "Start — 150 грн, 15 ГБ інтернету та 300 хвилин.",
    "Comfort — 200 грн, 30 ГБ інтернету та 600 хвилин.",
    "Unlimited — 300 грн, безлімітний інтернет.",
]

HOROSCOPES = [
    "Овен — сьогодні вдалий день для нових починань!",
    "Телець — на тебе чекають приємні новини!",
    "Близнюки — день буде сповнений цікавих знайомств!",
    "Рак — приділи час відпочинку.",
    "Лев — сьогодні ти зможеш досягти своєї мети!",
    "Діва — вдалий день для навчання.",
    "Терези — не бійся приймати рішення!",
    "Скорпіон — на тебе чекає сюрприз!",
    "Стрілець — спробуй щось нове!",
    "Козеріг — твої старання принесуть результат!",
    "Водолій — день буде сповнений ідей!",
    "Риби — довіряй своїй інтуїції!",
]

MOOD = random.choice(list(GREETINGS))

TOPICS = {
    "exit": ["вихід", "стоп", "бувай"],
    "help": ["допомога", "help", "що вмієш"],
    "greeting": ["привіт", "вітаю", "добрий день"],
    "time": ["котра година", "скільки часу", "час"],
    "joke": ["жарт", "анекдот", "пожартуй"],
    "quote": ["цитата", "мудрість", "порада"],
    "promotion": ["акція", "знижка", "пропозиція"],
    "tariff": ["тариф", "тарифи", "інтернет"],
    "horoscope": ["гороскоп", "зодіак", "прогноз"],
}


def say(text):
    """Друкує відповідь по літері, ніби асистент пише."""
    print(f"{NAME}: ", end="")
    for ch in text:
        print(ch, end="", flush=True)
        time.sleep(DELAY)
    print()


def analyze(user_text):
    """Визначає тему запиту за ключовими словами."""
    text = user_text.lower()
    for topic, words in TOPICS.items():
        for word in words:
            if word in text:
                return topic
    return "unknown"


def do_greeting():
    return random.choice(GREETINGS[MOOD])


def do_time():
    return "Зараз " + datetime.now().strftime("%H:%M")


def do_joke():
    return random.choice(JOKES)


def do_quote():
    return random.choice(QUOTES)


def do_promotion():
    return random.choice(PROMOTIONS)


def do_tariff():
    return random.choice(TARIFFS)


def do_horoscope():
    return random.choice(HOROSCOPES)


def do_help():
    return "Вмію: привіт, час, жарт, цитата, акція, тарифи, гороскоп, вихід."


ACTIONS = {
    "greeting": do_greeting,
    "time": do_time,
    "joke": do_joke,
    "quote": do_quote,
    "promotion": do_promotion,
    "tariff": do_tariff,
    "horoscope": do_horoscope,
    "help": do_help,
}


def main():
    say(f"Привіт! Я {NAME}, віртуальний оператор {OPERATOR}!")
    say(f"Сьогодні в мене {MOOD} настрій.")
    say("Напиши «допомога», щоб побачити команди.")
    while True:
        user_text = input("Ти: ")
        topic = analyze(user_text)
        if topic == "exit":
            say("Дякую, що користуєшся SkyMobile! До зустрічі!")
            break
        action = ACTIONS.get(topic)
        if action:
            say(action())
        else:
            say("Цього я ще не вмію. Напиши «допомога».")


if __name__ == "__main__":
    main()
