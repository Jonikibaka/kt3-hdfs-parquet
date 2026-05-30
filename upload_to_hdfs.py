"""
КТ3 — Загрузка данных в HDFS
Шаг 2: Загрузка Parquet-файлов в HDFS через hdfs Python-клиент

Требуется: pip install hdfs pyarrow pandas
HDFS WebUI: http://localhost:9870
"""

import os
import pandas as pd
from hdfs import InsecureClient

# ─── Параметры подключения ──────────────────────────────────────────────────
HDFS_URL  = "http://localhost:9870"
HDFS_USER = "hadoop"
HDFS_DIR  = "/user/data"          # директория назначения в HDFS
LOCAL_DIR = "./data"              # папка с Parquet-файлами

# ─── Файлы для загрузки ─────────────────────────────────────────────────────
FILES = [
    "events_2018.parquet",
    "holidays.parquet",
]

# ─── Подключение к HDFS ─────────────────────────────────────────────────────
print(f"Подключаемся к HDFS: {HDFS_URL}")
client = InsecureClient(HDFS_URL, user=HDFS_USER)

# Создаём директорию, если не существует
client.makedirs(HDFS_DIR)
print(f"HDFS-директория '{HDFS_DIR}' готова.\n")

# ─── Загрузка файлов ─────────────────────────────────────────────────────────
for filename in FILES:
    local_path = os.path.join(LOCAL_DIR, filename)
    hdfs_path  = f"{HDFS_DIR}/{filename}"

    if not os.path.exists(local_path):
        print(f"[SKIP] Файл не найден: {local_path}")
        continue

    size_kb = os.path.getsize(local_path) / 1024
    print(f"Загружаем: {filename}  ({size_kb:.1f} KB)")

    # overwrite=True — перезаписываем, если файл уже есть
    client.upload(hdfs_path, local_path, overwrite=True)
    print(f"  [OK] → {hdfs_path}")

print("\nВсе файлы загружены в HDFS!")

# ─── Проверка: читаем список файлов из HDFS ──────────────────────────────────
print("\nСодержимое HDFS-директории:")
for item in client.list(HDFS_DIR, status=True):
    name, info = item
    print(f"  {name:<35} {info['length']:>10,} байт")

# ─── Проверка: читаем один Parquet обратно из HDFS через pandas ──────────────
print("\nПроверяем чтение events_2018.parquet из HDFS:")
with client.read(f"{HDFS_DIR}/events_2018.parquet") as reader:
    df = pd.read_parquet(reader, engine="pyarrow")

print(f"  Строк: {len(df)}, Столбцов: {len(df.columns)}")
print(df.head(3).to_string())
print("\nВсё работает корректно!")
