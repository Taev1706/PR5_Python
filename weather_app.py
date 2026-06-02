import requests
from key import API_KEY


def get_weather(city):
    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
        "lang": "ru"
    }

    try:
        response = requests.get(url, params=params, timeout=5)

        if response.status_code == 401:
            print("Ошибка: неверный API-ключ")
            return

        if response.status_code == 404:
            print("Ошибка: город не найден")
            return

        response.raise_for_status()

        data = response.json()

        print(f"Город: {data['name']}")
        print(f"Температура: {data['main']['temp']} C")
        print(f"Описание: {data['weather'][0]['description']}")
        print(f"Влажность: {data['main']['humidity']} %")
        print(f"Ветер: {data['wind']['speed']} м/с")

    except requests.exceptions.Timeout:
        print("Ошибка: превышено время ожидания (5 секунд)")


def main():
    city = input("Введите город: ")
    get_weather(city)

main()