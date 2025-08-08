import joblib
import pandas as pd
import numpy as np
from typing import Dict, Any
from prometheus_client import Counter, Gauge

# --- Создаем кастомные метрики ---
# Счетчик для количества предсказаний по типу здания
PREDICTIONS_BY_BUILDING_TYPE = Counter(
    'predictions_by_building_type',
    'Number of predictions by building type',
    ['building_type']
)

# Измеритель для отслеживания средней предсказанной цены
AVERAGE_PREDICTED_PRICE = Gauge(
    'average_predicted_price',
    'Average predicted price over the last few requests'
)

class FastApiHandler:
    """
    Класс-обработчик с логикой подсчета кастомных метрик.
    """
    def __init__(self):
        print("INFO:     Инициализация FastApiHandler...")
        self.preprocessor = joblib.load('models/preprocessor_v2_fitted.pkl')
        self.model = joblib.load('models/final_model_tuned.pkl')
        self.feature_list = joblib.load('models/final_features.pkl')
        self.numeric_features = ['total_area', 'living_area', 'kitchen_area', 'flats_count', 'floors_total', 'ceiling_height', 'floor', 'latitude', 'longitude']
        self.categorical_features = ['building_type_int', 'has_elevator', 'rooms', 'studio']
        print("INFO:     FastApiHandler успешно инициализирован.")

    def handle(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Основная функция для обработки запроса и обновления метрик.
        """
        try:
            user_id = params["user_id"]
            model_params = params["model_params"]
            raw_data = pd.DataFrame([model_params])

            # --- Основная логика предсказания ---
            transformed_data = self.preprocessor.transform(raw_data)
            onehot_cols = self.preprocessor.named_transformers_['categorical'].named_steps['onehot'].get_feature_names_out(self.categorical_features)
            poly_cols = self.preprocessor.named_transformers_['numeric_poly'].named_steps['poly'].get_feature_names_out(self.numeric_features)
            all_transformed_features = np.concatenate([poly_cols, onehot_cols])
            feature_map = {feature: i for i, feature in enumerate(all_transformed_features)}
            indices_to_keep_ordered = [feature_map[feature] for feature in self.feature_list]
            filtered_data = transformed_data[:, indices_to_keep_ordered]
            prediction = self.model.predict(filtered_data)
            final_prediction = prediction[0] if isinstance(prediction, np.ndarray) else prediction

            # --- Обновление кастомных метрик ---
            # 1. Увеличиваем счетчик для конкретного типа здания
            building_type = model_params.get('building_type_int', 'unknown')
            PREDICTIONS_BY_BUILDING_TYPE.labels(building_type=str(building_type)).inc()

            # 2. Устанавливаем текущее значение для измерителя цены
            AVERAGE_PREDICTED_PRICE.set(final_prediction)
            
            # Формируем ответ
            return {"user_id": user_id, "prediction": final_prediction}

        except Exception as e:
            return {"error": f"Произошла ошибка: {e}"}
