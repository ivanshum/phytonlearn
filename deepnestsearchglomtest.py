from glom import glom, Iter

# Нативный рекурсивный поиск
def find_all_ids_with_paths(data, current_path=None):
    if current_path is None:
        current_path = []
        
    results = []

    # Случай 1: Перед нами словарь (объект)
    if isinstance(data, dict):
        # Проверяем, есть ли id на текущем уровне
        if "id" in data:
            # Превращаем путь в строку вида "user.articles.0.id"
            path_str = ".".join(map(str, current_path + ["id"]))
            results.append({"id": data["id"], "path": path_str})
        
        # Идем вглубь по всем ключам
        for key, value in data.items():
            results.extend(find_all_ids_with_paths(value, current_path + [key]))

    # Случай 2: Перед нами список (массив)
    elif isinstance(data, list):
        # Перебираем элементы, добавляя их индекс в путь
        for index, item in enumerate(data):
            results.extend(find_all_ids_with_paths(item, current_path + [index]))

    return results

# Тестируем на ваших данных
data = {
    "user": {
        "id": 4,
        "articles": [
            {"id": 2, "meta": {"tags": ["python", "uv"]}},
            {"id": 1, "meta": {"tags": ["js", "bun"]}}
        ],
        "otherdata": [{"id": 3}]
    }
}

all_ids = find_all_ids_with_paths(data)

# Красиво выведем результат
for item in all_ids:
    print(f"Найдено: id={item['id']} по пути: {item['path']}")

# Если знаем структуру можно использовать glom
target_schema = {
    "user_id": "user.id",
    # Итерируемся по статьям и забираем их id
    "articles_ids": ("user.articles", ["id"]),
    # Итерируемся по otherdata и забираем их id
    "other_ids": ("user.otherdata", ["id"])
}

result = glom(data, target_schema)
print(result)