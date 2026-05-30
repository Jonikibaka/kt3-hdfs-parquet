# КТ3 — Загрузка данных в HDFS

**Студент:** Чижевский Илья  
**Дисциплина:** Распределённые системы хранения данных  
**Преподаватель:** Шевырев Сергей Леонидович

---

## Описание

Практическая работа по загрузке данных в HDFS (Hadoop Distributed File System).

### Шаги выполнения:
1. Загрузка датасетов локально
2. Нормализация данных (очистка, приведение типов)
3. Конвертация в формат Parquet (сжатие Snappy)
4. Развёртывание HDFS-кластера через Docker
5. Загрузка Parquet-файлов в HDFS

---

## Датасеты

| Файл | Описание | Записей |
|------|----------|---------|
| `data/events_2018.parquet` | События Open Data Day 2018 (мировые мероприятия) | 406 |
| `data/holidays.parquet` | Государственные праздники Канады (2012–2021) | 205 |

Исходники: [Events 2018 (Kaggle)](https://www.kaggle.com/datasets/saketk511/world-important-events-ancient-to-modern)

---

## Структура проекта

```
├── data/
│   ├── events_2018.parquet   # Нормализованный датасет событий
│   └── holidays.parquet      # Нормализованный датасет праздников
├── normalize_and_convert.py  # Нормализация CSV → Parquet
├── upload_to_hdfs.py         # Загрузка Parquet в HDFS (Python-клиент)
├── docker-compose.yml        # Hadoop HDFS кластер (NameNode + DataNode)
├── hadoop.env                # Конфигурация Hadoop
└── README.md
```

---

## Запуск

### 1. Установка зависимостей
```bash
pip install pandas pyarrow hdfs
```

### 2. Нормализация и конвертация в Parquet
```bash
python normalize_and_convert.py
```

### 3. Запуск HDFS через Docker
```bash
docker-compose -p hdfs up -d
```
Веб-интерфейс NameNode: http://localhost:9870

### 4. Загрузка файлов в HDFS
```bash
# Через docker exec
docker cp data/events_2018.parquet namenode:/tmp/events_2018.parquet
docker cp data/holidays.parquet namenode:/tmp/holidays.parquet
docker exec namenode hdfs dfs -mkdir -p /user/data
docker exec namenode hdfs dfs -put /tmp/events_2018.parquet /user/data/
docker exec namenode hdfs dfs -put /tmp/holidays.parquet /user/data/

# Проверка
docker exec namenode hdfs dfs -ls /user/data
```

### 5. Проверка через Python
```bash
python upload_to_hdfs.py
```

---

## Технологии

- Python 3.11, pandas, pyarrow
- Apache Hadoop 3.3.6 (Docker: `apache/hadoop:3`)
- Docker Compose
- Формат Parquet + сжатие Snappy
