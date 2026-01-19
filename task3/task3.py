import sys, json, re


def from_docx_to_json(file):
    """
    Извлекает JSON из текста файла .docx
    """

    with open(file, 'r', encoding='utf-8') as f:
        text = f.read()

    text = text.replace('\\"', '"').replace('\\[', '[').replace('\\]', ']')
    match = re.search(r'(\{.*\}|\[.*\])', text, re.DOTALL)
    return json.loads(match.group(1))


def recurse_fill(data, value):
    """
    Рекурсивно заполняет значения по структуре
    """
    if isinstance(data, dict):
        if 'id' in data and data['id'] in value:
            data['value'] = value[data['id']]
        for key in data:
            if key != 'value':
                data[key] = recurse_fill(data[key], value)
    elif isinstance(data, list):
        data = [recurse_fill(item, value) for item in data]
    return data


if len(sys.argv) == 4:
    tests_data = from_docx_to_json(sys.argv[1])
    values_data = from_docx_to_json(sys.argv[2])

    value = {item['id']: item['value'] for item in values_data['values']}
    filled_tests = recurse_fill(tests_data, value)  # заполнение значений

    with open(sys.argv[3], 'w', encoding='utf-8') as f:
        json.dump(filled_tests, f, ensure_ascii=False, indent=2)  # запись результата

else:
    print("Запуск: python program.py tests.docx values.docx report.json")
