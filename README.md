# Data Science portfolio

[![GitHub](https://img.shields.io/badge/GitHub-aleksandr0993-181717?logo=github)](https://github.com/aleksandr0993)

Bilingual storefront for **10 machine-learning notebooks** from the Yandex Practicum Data Scientist course. Exploratory analysis and the canonical mobile-tariff write-up live in the sibling repo [**Data-analysis-projects**](https://github.com/aleksandr0993/Data-analysis-projects).

Notebook conclusions stay in Russian. Metrics below come from the latest executed outputs.

## Projects

| Project | Task | Stack | Metric | Result |
|---|---|---|---|---|
| [Car price prediction](car-price-prediction.ipynb) | Regression: used-car market price | pandas, sklearn, LightGBM, XGBoost | RMSE | **1717** (LightGBM, full test set) |
| [Taxi orders forecasting](taxi-orders-forecasting.ipynb) | Time series: next-hour order count | pandas, statsmodels (ARIMA), sklearn, LightGBM | RMSE | **46.4** vs threshold ≤ 48 (LightGBM) |
| [Toxic comments classification](toxic-comments-classification.ipynb) | NLP: binary comment classification | nltk, TF-IDF, sklearn, PyTorch, transformers (BERT) | F1 | **0.78** (TF-IDF + LogReg); BERT embeddings are a subsample experiment |
| [Age prediction from photos](customer-age-prediction-cv.ipynb) | CV: age regression from a photo | TensorFlow / Keras, ResNet50 | MAE | **6.57** vs threshold < 8 (trained in the GPU trainer) |
| [Bank customer churn](bank-customer-churn.ipynb) | Classification with class imbalance | pandas, sklearn (RF, SVC, LogReg, KNN, NB, LDA) | F1 / AUC-ROC | **F1 = 0.60, AUC-ROC = 0.84** (Random Forest, selected on validation) vs F1 ≥ 0.59 |
| [Steel temperature prediction](steel-temperature-prediction.ipynb) | Regression: final melt temperature | pandas, sklearn, LightGBM, mlxtend | MAE | **7.08** (Random Forest on cleaned data, selected by CV) |
| [Gold recovery prediction](gold-recovery-prediction.ipynb) | Regression: gold recovery at two cleaning stages | pandas, sklearn | sMAPE | **9.28** (RandomForest) vs **9.44** for the median baseline |
| [Oil well location](oil-well-location.ipynb) | Regression + bootstrap risk: choose a drilling region | pandas, sklearn, bootstrap | Profit / risk | Region 2: mean profit **537 million RUB**, loss risk 0.9% |
| [Mobile plan recommendation](mobile-tariff-recommendation.ipynb) | Classification: recommend a mobile plan | pandas, sklearn | Accuracy | **0.812** vs threshold ≥ 0.75 (Random Forest). Canonical write-up: [analysis project 02](https://github.com/aleksandr0993/Data-analysis-projects/tree/master/projects/02-mobile-plan-recommendation) |
| [Personal data protection](personal-data-protection.ipynb) | Linear algebra: invertible feature transform without quality loss | numpy, pandas, sklearn | R² | R² stays 0.4246 before and after the transform |

## Data

Educational datasets from Yandex Practicum. Notebooks call `load_dataset` from `portfolio_data.py`: the CSV is read from `datasets/` next to that module, otherwise downloaded from `code.s3.yandex.net`. Jupyter does not need to start in a specific working directory.

Exceptions:

- **Age prediction from photos** — the image dataset (based on ChaLearn APPA-REAL) was available only in the Practicum GPU environment; the notebook keeps the saved training results. EDA on `labels.csv` does not need TensorFlow. Training cells: `pip install -r requirements-cv.txt`.
- **Steel temperature prediction** — CSVs from S3 (`data_*_new.csv`); if the mirror is unavailable, put the files in `datasets/`.

## How to run

```bash
pip install -r requirements.txt          # most projects
pip install -r requirements-nlp.txt      # + NLP (PyTorch, transformers)
pip install -r requirements-cv.txt       # + CV (TensorFlow), if retraining
jupyter lab
```

CSV loading lives in [`portfolio_data.py`](portfolio_data.py) (`load_dataset`): local `datasets/` next to the module, otherwise the `code.s3.yandex.net` mirror.

The tabular and NLP notebooks can be re-run top to bottom when the datasets and listed dependencies are available. The photo-age notebook is a saved training result: the image dataset is not publicly available, so a full re-run is not possible. Heavy stages: BERT embeddings (CPU, subsample) and hyperparameter search in the car-price and steel projects.

---

# Портфолио Data Science проектов

Учебные проекты курса [«Специалист по Data Science» Яндекс.Практикума](https://practicum.yandex.ru/data-scientist/), затем отрефакторенные: обновлены версии библиотек, устранены методологические ошибки (утечки данных, подбор моделей по тестовой выборке). Табличные и NLP-ноутбуки прогнаны заново, выводы сверены с фактическими результатами. Ноутбук компьютерного зрения сохранён с результатами обучения в GPU-тренажёре: датасет фотографий в открытом доступе отсутствует.

Разведочный анализ и каноническая версия проекта про тарифы: [**Data-analysis-projects**](https://github.com/aleksandr0993/Data-analysis-projects).

## Проекты

| Проект | Задача | Стек | Метрика | Результат |
|---|---|---|---|---|
| [Определение стоимости автомобилей](car-price-prediction.ipynb) | Регрессия: предсказание рыночной цены авто по характеристикам | pandas, sklearn, LightGBM, XGBoost | RMSE | **1717** (LightGBM, полный тест) |
| [Прогнозирование заказов такси](taxi-orders-forecasting.ipynb) | Временные ряды: прогноз количества заказов на следующий час | pandas, statsmodels (ARIMA), sklearn, LightGBM | RMSE | **46.4** при пороге ≤ 48 (LightGBM) |
| [Классификация токсичных комментариев](toxic-comments-classification.ipynb) | NLP: бинарная классификация комментариев | nltk, TF-IDF, sklearn, PyTorch, transformers (BERT) | F1 | **0.78** (TF-IDF + LogReg); BERT-эмбеддинги — эксперимент на подвыборке |
| [Определение возраста по фото](customer-age-prediction-cv.ipynb) | CV: регрессия возраста по фотографии | TensorFlow / Keras, ResNet50 | MAE | **6.57** при пороге < 8 (обучение выполнялось в GPU-тренажёре) |
| [Отток клиентов банка](bank-customer-churn.ipynb) | Классификация с дисбалансом классов: прогноз ухода клиента | pandas, sklearn (RF, SVC, LogReg, KNN, NB, LDA) | F1 / AUC-ROC | **F1 = 0.60, AUC-ROC = 0.84** (Random Forest, выбор по валидации) при пороге F1 ≥ 0.59 |
| [Прогноз температуры стали](steel-temperature-prediction.ipynb) | Регрессия: предсказание конечной температуры плавки для экономии электроэнергии | pandas, sklearn, LightGBM, mlxtend | MAE | **7.08** (Random Forest на очищенных данных, выбор по CV) |
| [Восстановление золота из руды](gold-recovery-prediction.ipynb) | Регрессия: коэффициент восстановления золота на двух стадиях очистки | pandas, sklearn | sMAPE | **9.28** (RandomForest) против **9.44** у константной модели (медиана) |
| [Выбор локации для скважины](oil-well-location.ipynb) | Регрессия + оценка рисков (bootstrap): выбор региона добычи | pandas, sklearn, bootstrap | Прибыль / риск | Регион 2: средняя прибыль **537 млн руб.**, риск убытков 0.9% |
| [Рекомендация тарифов](mobile-tariff-recommendation.ipynb) | Классификация: подбор мобильного тарифа | pandas, sklearn | Accuracy | **0.812** при пороге ≥ 0.75 (Random Forest). Канонический разбор: [проект 02 в Data-analysis-projects](https://github.com/aleksandr0993/Data-analysis-projects/tree/master/projects/02-mobile-plan-recommendation) |
| [Защита персональных данных](personal-data-protection.ipynb) | Линейная алгебра: обратимое преобразование признаков без потери качества модели | numpy, pandas, sklearn | R² | R² не меняется: 0.4246 до и после преобразования (доказано и проверено) |

## Данные

Датасеты — учебные, из курса Яндекс.Практикума. Ноутбуки используют общую функцию `load_dataset` из `portfolio_data.py`: файл ищется в `datasets/` рядом с этим модулем, иначе скачивается с `code.s3.yandex.net`. Запуск Jupyter не привязан к текущей рабочей директории.

Исключения:

- **Определение возраста по фото** — датасет изображений (на основе ChaLearn APPA-REAL) предоставлялся только в GPU-окружении Практикума; ноутбук сохранён с готовыми результатами обучения. EDA по `labels.csv` не требует TensorFlow. Обучающие ячейки: `pip install -r requirements-cv.txt`.
- **Прогноз температуры стали** — CSV из S3 (`data_*_new.csv`); при недоступности зеркала положите файлы в `datasets/`.

## Запуск

```bash
pip install -r requirements.txt          # большинство проектов
pip install -r requirements-nlp.txt      # + NLP (PyTorch, transformers)
pip install -r requirements-cv.txt       # + CV (TensorFlow), при необходимости переобучения
jupyter lab
```

Загрузка CSV вынесена в [`portfolio_data.py`](portfolio_data.py) (`load_dataset`): локальная папка `datasets/` рядом с модулем, иначе зеркало `code.s3.yandex.net`.

Табличные и NLP-ноутбуки можно выполнить сверху вниз при наличии данных и указанных зависимостей. Ноутбук возраста по фото — сохранённый результат обучения: датасет фотографий недоступен, полный перезапуск невозможен. Тяжёлые этапы: BERT-эмбеддинги (CPU, подвыборка) и перебор гиперпараметров в проектах про автомобили и сталь.
