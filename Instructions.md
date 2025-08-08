# Инструкции по запуску микросервиса

Каждая инструкция выполняется из директории репозитория mle-sprint3-completed
Если необходимо перейти в поддиректорию, напишите соотвесвтующую команду

  ## 1. FastAPI микросервис в виртуальном окружение
  ```python
  # команды создания виртуального окружения
  python -m venv venv
  source venv/bin/activate

  cd services/
  # и установки необходимых библиотек в него
  pip install -r requirements.txt

  # команда запуска сервиса с помощью uvicorn
  uvicorn ml_service.main:app --host 0.0.0.0 --port 8000 --reload
  ```

  ### Пример curl-запроса к микросервису

```bash
curl -X 'POST' \
  'http://localhost:8000/predict' \
  -H 'Content-Type: application/json' \
  -d '{
    "user_id": "uvicorn-123",
    "model_params": {
      "total_area": 70.0,
      "living_area": 50.0,
      "kitchen_area": 10.0,
      "build_year": 2015,
      "flats_count": 150,
      "floors_total": 20,
      "ceiling_height": 2.8,
      "floor": 12,
      "latitude": 55.80,
      "longitude": 37.50,
      "building_type_int": 4,
      "has_elevator": 1,
      "rooms": 3,
      "studio": 0
    }
  }'
```


## 2. FastAPI микросервис в Docker-контейнере

```bash
# команда перехода в нужную директорию
cd services/
# команда для запуска микросервиса в режиме docker
docker build -t realty-prediction-service .

Укажите APP_PORT номер порта и AUTHOR в файле .env

docker run -d -p 8000:8000 --env-file .env --name realty-service realty-prediction-service


#!!!Если нужно остановить и удалить!!!
# Остановка контейнера
docker stop realty-service

# Удаление контейнера
docker rm realty-service
```

### Пример curl-запроса к микросервису

```bash
curl -X 'POST' \
  'http://localhost:8000/predict' \
  -H 'Content-Type: application/json' \
  -d '{
    "user_id": "docker-123",
    "model_params": {
      "total_area": 70.0,
      "living_area": 50.0,
      "kitchen_area": 10.0,
      "build_year": 2015,
      "flats_count": 150,
      "floors_total": 20,
      "ceiling_height": 2.8,
      "floor": 12,
      "latitude": 55.80,
      "longitude": 37.50,
      "building_type_int": 4,
      "has_elevator": 1,
      "rooms": 3,
      "studio": 0
    }
  }'
```

## 3. Docker compose для микросервиса и системы моониторинга

```bash
# команда перехода в нужную директорию
cd services/

Укажите логин и пароль от Grafana в файле .env
# команда для запуска микросервиса в режиме docker compose
docker compose up --build
```

### Пример curl-запроса к микросервису

```bash
curl -X 'POST' \
  'http://localhost:8000/predict' \
  -H 'Content-Type: application/json' \
  -d '{
    "user_id": "compose-123",
    "model_params": {
      "total_area": 70.0,
      "living_area": 50.0,
      "kitchen_area": 10.0,
      "build_year": 2015,
      "flats_count": 150,
      "floors_total": 20,
      "ceiling_height": 2.8,
      "floor": 12,
      "latitude": 55.80,
      "longitude": 37.50,
      "building_type_int": 4,
      "has_elevator": 1,
      "rooms": 3,
      "studio": 0
    }
  }'
```

## 4. Скрипт симуляции нагрузки
Скрипт load_test.py генерирует 100 случайных запросов в течение примерно 2 минут, чтобы создать нагрузку на сервис и сгенерировать данные для дашборда.

```
# команды необходимые для запуска скрипта
# Активируйте виртуальное окружение
source venv/bin/activate

# Запустите скрипт симуляции нагрузки
python services/load_test.py
```

Адреса сервисов:
- микросервис: http://localhost:8000 [docs, metrics]
- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000