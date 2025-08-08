from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd
from .handler import FastApiHandler
# Импортируем инструмент для метрик
from prometheus_fastapi_instrumentator import Instrumentator
from prometheus_client import make_asgi_app

# --- Модели данных Pydantic ---

class ModelParams(BaseModel):
    """Вложенная модель для параметров, которые идут в модель."""
    total_area: float
    living_area: float
    kitchen_area: float
    build_year: int
    flats_count: int
    floors_total: int
    ceiling_height: float
    floor: int
    latitude: float
    longitude: float
    building_type_int: int
    has_elevator: int
    rooms: int
    studio: int

class InputData(BaseModel):
    """Основная модель входных данных."""
    user_id: str
    model_params: ModelParams

    class Config:
        json_schema_extra = {
            "example": {
                "user_id": "user-123-abc",
                "model_params": {
                    "total_area": 65.0, "living_area": 45.0, "kitchen_area": 9.5,
                    "build_year": 2010, "flats_count": 200, "floors_total": 16,
                    "ceiling_height": 2.7, "floor": 8, "latitude": 55.75,
                    "longitude": 37.61, "building_type_int": 4, "has_elevator": 1,
                    "rooms": 2, "studio": 0
                }
            }
        }

class PredictionResponse(BaseModel):
    user_id: str
    prediction: float

# --- Приложение FastAPI ---
app = FastAPI()

# --- Добавляем экспортер метрик ---
# Этот код создаст эндпоинт /metrics, который будет отдавать данные для Prometheus
# 1. Инструментируем приложение для СТАНДАРТНЫХ метрик (запросы, задержки и т.д.)
#    Мы БОЛЬШЕ НЕ используем .expose() здесь.
Instrumentator().instrument(app)

# 2. Создаем отдельное ASGI-приложение для метрик. Оно будет обслуживать
#    и стандартные, и наши КАСТОМНЫЕ метрики из prometheus_client.
metrics_app = make_asgi_app()
app.mount("/metrics", metrics_app)

# Создаем единственный экземпляр обработчика при старте приложения
app.handler = FastApiHandler()

@app.post("/predict", response_model=PredictionResponse, tags=["Prediction"])
def make_prediction(request: InputData):
    """
    Принимает JSON с признаками квартиры и возвращает предсказанную цену.
    """
    params = request.model_dump()
    result = app.handler.handle(params)
    
    if "error" in result:
        raise HTTPException(status_code=400, detail=result["error"])
    
    return result