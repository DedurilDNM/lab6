# Лабораторная работа №6. Деревья решений и ансамблевые методы

Вариант 9. Выполнил: Дементьев А.А., группа ИИ/б-25-3-о.

- Датасет: Phoneme, OpenML ID 1489: https://www.openml.org/search?type=data&id=1489
- Задача: бинарная классификация звуков речи (класс 1 назальные, класс 2 оральные)
- Методы: Extra Trees, XGBoost, Stacking

## Запуск

```
pip install -r requirements.txt
python src/download_data.py --variant V9
jupyter notebook notebooks/
```

Датасет в репозиторий не выкладывается, его скачивает скрипт `src/download_data.py`.

Ноутбуки:
- `01_data_processing.ipynb` загрузка, EDA, разбиение
- `02_decision_tree.ipynb` дерево решений
- `03_ensembles_comparison.ipynb` ансамбли и важность признаков

## Результаты на тесте

| Модель | CV ROC-AUC | Test ROC-AUC | Test F1 | Test Recall |
|---|---|---|---|---|
| Decision Tree | 0,902 | 0,908 | 0,749 | 0,830 |
| **Extra Trees** | **0,965** | **0,952** | **0,823** | **0,858** |
| XGBoost | 0,955 | 0,941 | 0,784 | 0,798 |
| Stacking | 0,965 | 0,952 | 0,815 | 0,798 |

F1 и Recall для класса 2. Лучшая модель Extra Trees. Самые важные признаки V4, V3 и V1.
