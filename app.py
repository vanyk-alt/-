from jinja2 import Environment, FileSystemLoader

env = Environment(loader=FileSystemLoader('templates'))
template = env.get_template('todo.html')

# Вот они, НАШИ ДАННЫЕ (то, ради чего всё затевалось)
tasks_list = [
    "Купить хлеб",
    "Выгулять собаку",
    "Повторить Jinja2",
    "Позвонить маме"
    "Пройти тест по Git"
]

# Передаём список в шаблон под именем 'tasks'
output = template.render(tasks=tasks_list)

with open('output.html', 'w', encoding='utf-8') as f:
    f.write(output)

print("✅ Готово! Список задач передан в шаблон.")