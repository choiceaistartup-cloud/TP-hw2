# Менеджер питания

Проект для домашнего задания по ООП, тестированию и Git.

В проекте реализованы классы:
- `Ingredient`
- `Recipe`
- `ShoppingList`
- `DietaryRecipe`

## Установка

```bash
git clone https://github.com/choiceaistartup-cloud/TP-hw2.git
cd TP-hw2
pip install -r requirements.txt
```

## Запуск тестов

```bash
pytest
```

## Пример использования

```python
from recipes import Ingredient, Recipe, ShoppingList
pizza = Recipe("Пицца")
pizza.add_ingredient(Ingredient("Мука", 500, "г"))
pizza.add_ingredient(Ingredient("Сыр", 200, "г"))
lst = ShoppingList()
lst.add_recipe(pizza, 2)
for ingredient in lst.get_list():
    print(ingredient)
```

## Автор

ФИО: Жиляков Иван Константинович
Группа: ББИ2507
