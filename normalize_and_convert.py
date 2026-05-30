"""
КТ3 — Загрузка данных в HDFS
Шаг 1: Нормализация CSV-датасетов и конвертация в Parquet

Датасеты:
  - Events 2018.csv  (события мирового масштаба, 2018)
  - holidays.csv     (государственные праздники, 2012-2021)
"""

import pandas as pd
import os

# ─── Пути ───────────────────────────────────────────────────────────────────
INPUT_DIR  = "."          # папка с исходными CSV
OUTPUT_DIR = "./data"     # папка, куда сохраняются Parquet-файлы

os.makedirs(OUTPUT_DIR, exist_ok=True)


# ════════════════════════════════════════════════════════════════════════════
# 1. Events 2018
# ════════════════════════════════════════════════════════════════════════════
print("=" * 60)
print("Датасет 1 — Events 2018")
print("=" * 60)

events = pd.read_csv(os.path.join(INPUT_DIR, "Events 2018.csv"))

print("Исходные столбцы :", list(events.columns))
print("Форма            :", events.shape)
print("Пропуски:\n", events.isnull().sum())
print()

# --- Нормализация ---
# 1. Переименуем столбцы: убираем пробелы, приводим к нижнему регистру
events.columns = [c.strip().lower().replace(" ", "_") for c in events.columns]

# 2. Убираем строки без координат (Latitude/Longitude = NaN)
events = events.dropna(subset=["latitude", "longitude"])

# 3. Приводим числовые колонки к нужным типам
events["latitude"]  = pd.to_numeric(events["latitude"],  errors="coerce")
events["longitude"] = pd.to_numeric(events["longitude"], errors="coerce")
events["number_of_participants"] = pd.to_numeric(
    events["number_of_participants"], errors="coerce"
).fillna(0).astype(int)

# 4. Убираем строки-дубликаты
events = events.drop_duplicates()

# 5. Сбрасываем индекс
events = events.reset_index(drop=True)

print("После нормализации:")
print("  Форма:", events.shape)
print("  Типы:\n", events.dtypes)
print(events.head(3).to_string())
print()

# --- Конвертация в Parquet ---
out_events = os.path.join(OUTPUT_DIR, "events_2018.parquet")
events.to_parquet(out_events, engine="pyarrow", compression="snappy", index=False)
print(f"[OK] Сохранён: {out_events}  ({os.path.getsize(out_events):,} байт)")
print()


# ════════════════════════════════════════════════════════════════════════════
# 2. Holidays
# ════════════════════════════════════════════════════════════════════════════
print("=" * 60)
print("Датасет 2 — Holidays")
print("=" * 60)

holidays = pd.read_csv(os.path.join(INPUT_DIR, "holidays.csv"))

print("Исходные столбцы :", list(holidays.columns))
print("Форма            :", holidays.shape)
print("Пропуски:\n", holidays.isnull().sum())
print()

# --- Нормализация ---
# 1. Переименуем столбцы
holidays.columns = [c.strip().lower() for c in holidays.columns]

# 2. Приводим поле date к типу datetime
holidays["date"] = pd.to_datetime(holidays["date"], errors="coerce")

# 3. Убираем строки с некорректными датами
holidays = holidays.dropna(subset=["date"])

# 4. Убираем дубликаты
holidays = holidays.drop_duplicates()

# 5. Сортируем по дате
holidays = holidays.sort_values("date").reset_index(drop=True)

print("После нормализации:")
print("  Форма:", holidays.shape)
print("  Типы:\n", holidays.dtypes)
print(holidays.head(5).to_string())
print()

# --- Конвертация в Parquet ---
out_holidays = os.path.join(OUTPUT_DIR, "holidays.parquet")
holidays.to_parquet(out_holidays, engine="pyarrow", compression="snappy", index=False)
print(f"[OK] Сохранён: {out_holidays}  ({os.path.getsize(out_holidays):,} байт)")

print()
print("=" * 60)
print("Готово! Все Parquet-файлы сохранены в папку:", OUTPUT_DIR)
print("=" * 60)
