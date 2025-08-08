import requests
import json
import time
import random
import uuid

# Адрес вашего локально запущенного сервиса
URL = "http://localhost:8000/predict"

print("Начало отправки запросов для симуляции нагрузки...")

for i in range(100):
    try:
        # Генерируем случайные, но правдоподобные данные
        data = {
            "user_id": str(uuid.uuid4()),
            "model_params": {
                "total_area": round(random.uniform(30.0, 150.0), 2),
                "living_area": round(random.uniform(20.0, 100.0), 2),
                "kitchen_area": round(random.uniform(5.0, 25.0), 2),
                "build_year": random.randint(1980, 2023),
                "flats_count": random.randint(50, 500),
                "floors_total": random.randint(5, 25),
                "ceiling_height": round(random.uniform(2.5, 3.5), 2),
                "floor": random.randint(1, 25),
                "latitude": round(random.uniform(55.5, 55.9), 4),
                "longitude": round(random.uniform(37.3, 37.9), 4),
                "building_type_int": random.randint(1, 5),
                "has_elevator": random.randint(0, 1),
                "rooms": random.randint(1, 5),
                "studio": random.randint(0, 1)
            }
        }

        # Отправляем POST-запрос
        response = requests.post(URL, data=json.dumps(data), headers={"Content-Type": "application/json"})

        # Выводим статус и результат
        if response.status_code == 200:
            print(f"Запрос {i+1}: Успех | Статус: {response.status_code} | Ответ: {response.json()}")
        else:
            print(f"Запрос {i+1}: Ошибка | Статус: {response.status_code} | Ответ: {response.text}")

        # Случайная задержка между запросами от 0.5 до 2 секунд
        time.sleep(random.uniform(0.5, 2.0))

    except requests.exceptions.RequestException as e:
        print(f"Запрос {i+1}: Не удалось подключиться к сервису. Ошибка: {e}")
        time.sleep(5) # Ждем 5 секунд перед следующей попыткой

print("Симуляция нагрузки завершена.")
