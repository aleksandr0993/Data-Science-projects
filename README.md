# Портфолио Data Science проектов

Учебные проекты, выполненные в рамках курса [«Специалист по Data Science» Яндекс.Практикума](https://practicum.yandex.ru/data-scientist/), а затем отрефакторенные: обновлены версии библиотек, устранены методологические ошибки (утечки данных, подбор моделей по тестовой выборке), все ноутбуки прогнаны заново, выводы сверены с фактическими результатами.

## Проекты

| Проект | Задача | Стек | Метрика | Результат |
|---|---|---|---|---|
| [Определение стоимости автомобилей](car-price-prediction.ipynb) | Регрессия: предсказание рыночной цены авто по характеристикам | pandas, sklearn, LightGBM, XGBoost | RMSE | **1405** (LightGBM) |
| [Прогнозирование заказов такси](taxi-orders-forecasting.ipynb) | Временные ряды: прогноз количества заказов на следующий час | pandas, statsmodels (ARIMA), sklearn, LightGBM | RMSE | **44.6** при пороге ≤ 48 (LightGBM) |
| [Классификация токсичных комментариев](toxic-comments-classification.ipynb) | NLP: бинарная классификация комментариев | nltk, TF-IDF, sklearn, PyTorch, transformers (BERT) | F1 | **0.78** (TF-IDF + LogReg); BERT-эмбеддинги — эксперимент на подвыборке |
| [Определение возраста по фото](customer-age-prediction-cv.ipynb) | CV: регрессия возраста по фотографии | TensorFlow / Keras, ResNet50 | MAE | **6.57** при пороге < 8 (обучение выполнялось в GPU-тренажёре) |
| [Отток клиентов банка](bank-customer-churn.ipynb) | Классификация с дисбалансом классов: прогноз ухода клиента | pandas, sklearn (RF, SVC, LogReg, KNN, NB, LDA) | F1 / AUC-ROC | **F1 = 0.61, AUC-ROC = 0.85** (SVC) при пороге F1 ≥ 0.59 |
| [Прогноз температуры стали](steel-temperature-prediction.ipynb) | Регрессия: предсказание конечной температуры плавки для экономии электроэнергии | pandas, sklearn, LightGBM, mlxtend | MAE | **6.60** (LightGBM на очищенных данных) |
| [Восстановление золота из руды](gold-recovery-prediction.ipynb) | Регрессия: коэффициент восстановления золота на двух стадиях очистки | pandas, sklearn | sMAPE | **9.25** (RandomForest) против **9.44** у константной модели (медиана) |
| [Выбор локации для скважины](oil-well-location.ipynb) | Регрессия + оценка рисков (bootstrap): выбор региона добычи | pandas, sklearn, bootstrap | Прибыль / риск | Регион 2: средняя прибыль **537 млн руб.**, риск убытков 0.9% |
| [Рекомендация тарифов](mobile-tariff-recommendation.ipynb) | Классификация: подбор мобильного тарифа | pandas, sklearn | Accuracy | **0.81** при пороге ≥ 0.75 (RandomForest) |
| [Защита персональных данных](personal-data-protection.ipynb) | Линейная алгебра: обратимое преобразование признаков без потери качества модели | numpy, pandas, sklearn | R² | R² не меняется: 0.4246 до и после преобразования (доказано и проверено) |

## Данные

Датасеты — учебные, из курса Яндекс.Практикума. Ноутбуки используют общую функцию `load_dataset` из `portfolio_data.py` (локальная `datasets/` → иначе `code.s3.yandex.net`).

Исключения:

- **Определение возраста по фото** — датасет изображений (на основе ChaLearn APPA-REAL) предоставлялся только в GPU-окружении Практикума; ноутбук сохранён с готовыми результатами обучения. Обучающие ячейки: `pip install -r requirements-cv.txt`.
- **Прогноз температуры стали** — CSV из S3 (`data_*_new.csv`); при недоступности зеркала положите файлы в `datasets/`.

## Запуск

```bash
pip install -r requirements.txt          # большинство проектов
pip install -r requirements-nlp.txt      # + NLP (PyTorch, transformers)
pip install -r requirements-cv.txt       # + CV (TensorFlow), при необходимости переобучения
jupyter lab
```

Загрузка CSV вынесена в [`portfolio_data.py`](portfolio_data.py) (`load_dataset`): локальная папка `datasets/`, иначе зеркало `code.s3.yandex.net`.

Каждый ноутбук выполняется сверху вниз. Тяжёлые этапы: BERT-эмбеддинги (CPU, подвыборка) и перебор гиперпараметров в проектах про автомобили и сталь.
