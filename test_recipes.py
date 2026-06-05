import pytest

from recipes import Ingredient, Recipe, ShoppingList, DietaryRecipe


class TestIngredient:
    def test_create_ingredient(self):
        ing = Ingredient("Мука", 500, "г")

        assert ing.name == "Мука"
        assert ing.quantity == 500.0
        assert ing.unit == "г"

    def test_quantity_must_be_positive(self):
        with pytest.raises(ValueError):
            Ingredient("Мука", 0, "г")

    def test_str(self):
        ing = Ingredient("Мука", 500, "г")

        assert str(ing) == "Мука: 500.0 г"

    def test_repr(self):
        ing = Ingredient("Мука", 500, "г")

        assert repr(ing) == "Ingredient('Мука', 500.0, 'г')"

    def test_equal_with_same_name_and_unit(self):
        ing1 = Ingredient("Мука", 500, "г")
        ing2 = Ingredient("Мука", 1000, "г")

        assert ing1 == ing2

    def test_not_equal_with_different_name(self):
        ing1 = Ingredient("Мука", 500, "г")
        ing2 = Ingredient("Сахар", 500, "г")

        assert ing1 != ing2

    def test_not_equal_with_different_unit(self):
        ing1 = Ingredient("Мука", 500, "г")
        ing2 = Ingredient("Мука", 1, "кг")

        assert ing1 != ing2


class TestRecipe:
    def test_create_recipe(self):
        ing = Ingredient("Мука", 500, "г")
        recipe = Recipe("Пицца", [ing])

        assert recipe.title == "Пицца"
        assert len(recipe.ingredients) == 1
        assert recipe.ingredients[0] == ing

    def test_add_new_ingredient(self):
        recipe = Recipe("Пицца")
        recipe.add_ingredient(Ingredient("Мука", 500, "г"))

        assert len(recipe.ingredients) == 1
        assert recipe.ingredients[0].name == "Мука"

    def test_add_same_ingredient(self):
        recipe = Recipe("Пицца")
        recipe.add_ingredient(Ingredient("Мука", 500, "г"))
        recipe.add_ingredient(Ingredient("Мука", 200, "г"))

        assert len(recipe.ingredients) == 1
        assert recipe.ingredients[0].quantity == 700.0

    def test_is_valid_ratio(self):
        assert Recipe.is_valid_ratio(2)
        assert Recipe.is_valid_ratio(0.5)
        assert not Recipe.is_valid_ratio(0)
        assert not Recipe.is_valid_ratio(-1)
        assert not Recipe.is_valid_ratio("2")

    def test_scale(self):
        recipe = Recipe("Пицца", [Ingredient("Мука", 500, "г")])

        scaled = recipe.scale(2)

        assert scaled is not recipe
        assert isinstance(scaled, Recipe)
        assert scaled.ingredients[0].quantity == 1000.0
        assert recipe.ingredients[0].quantity == 500.0

    def test_scale_with_wrong_ratio(self):
        recipe = Recipe("Пицца", [Ingredient("Мука", 500, "г")])

        with pytest.raises(ValueError):
            recipe.scale(0)

    def test_len(self):
        recipe = Recipe("Пицца")
        recipe.add_ingredient(Ingredient("Мука", 500, "г"))
        recipe.add_ingredient(Ingredient("Мука", 200, "г"))
        recipe.add_ingredient(Ingredient("Сыр", 100, "г"))

        assert len(recipe) == 2

    def test_str(self):
        recipe = Recipe("Пицца", [Ingredient("Мука", 500, "г")])

        assert str(recipe) == "Пицца\nМука: 500.0 г"


class TestShoppingList:
    def test_add_recipe(self):
        recipe = Recipe("Пицца", [Ingredient("Мука", 500, "г")])
        lst = ShoppingList()

        lst.add_recipe(recipe, 2)
        items = lst.get_list()

        assert len(items) == 1
        assert items[0].name == "Мука"
        assert items[0].quantity == 1000.0

    def test_add_recipe_with_wrong_portions(self):
        recipe = Recipe("Пицца")
        lst = ShoppingList()

        with pytest.raises(ValueError):
            lst.add_recipe(recipe, 0)

    def test_remove_recipe(self):
        pizza = Recipe("Пицца", [Ingredient("Мука", 500, "г")])
        cake = Recipe("Кекс", [Ingredient("Сахар", 100, "г")])
        lst = ShoppingList()

        lst.add_recipe(pizza, 1)
        lst.add_recipe(cake, 1)
        lst.remove_recipe("Пицца")

        items = lst.get_list()

        assert len(items) == 1
        assert items[0].name == "Сахар"

    def test_remove_missing_recipe(self):
        recipe = Recipe("Пицца", [Ingredient("Мука", 500, "г")])
        lst = ShoppingList()
        lst.add_recipe(recipe, 1)

        lst.remove_recipe("Суп")

        assert len(lst.get_list()) == 1

    def test_get_list(self):
        pizza = Recipe("Пицца", [Ingredient("Мука", 500, "г"), Ingredient("Сыр", 100, "г")])
        cake = Recipe("Кекс", [Ingredient("Мука", 200, "г"), Ingredient("Яйцо", 2, "шт")])
        lst = ShoppingList()

        lst.add_recipe(pizza, 1)
        lst.add_recipe(cake, 1)
        items = lst.get_list()

        assert items[0].name == "Мука"
        assert items[0].quantity == 700.0
        assert items[1].name == "Сыр"
        assert items[2].name == "Яйцо"

    def test_add_lists(self):
        pizza = Recipe("Пицца", [Ingredient("Мука", 500, "г")])
        cake = Recipe("Кекс", [Ingredient("Сахар", 100, "г")])
        list1 = ShoppingList()
        list2 = ShoppingList()

        list1.add_recipe(pizza, 1)
        list2.add_recipe(cake, 1)

        list3 = list1 + list2

        assert len(list3.get_list()) == 2
        assert len(list1.get_list()) == 1
        assert len(list2.get_list()) == 1

    def test_add_lists_with_same_ingredient(self):
        pizza = Recipe("Пицца", [Ingredient("Мука", 500, "г")])
        cake = Recipe("Кекс", [Ingredient("Мука", 200, "г")])
        list1 = ShoppingList()
        list2 = ShoppingList()

        list1.add_recipe(pizza, 1)
        list2.add_recipe(cake, 1)

        list3 = list1 + list2
        items = list3.get_list()

        assert len(items) == 1
        assert items[0].name == "Мука"
        assert items[0].quantity == 700.0


class TestDietaryRecipe:
    def test_create_dietary_recipe(self):
        recipe = DietaryRecipe("Пицца", "веган", [Ingredient("Мука", 500, "г")])

        assert recipe.title == "Пицца"
        assert recipe.diet_type == "веган"
        assert len(recipe.ingredients) == 1

    def test_scale(self):
        recipe = DietaryRecipe("Пицца", "веган", [Ingredient("Мука", 500, "г")])

        scaled = recipe.scale(2)

        assert isinstance(scaled, DietaryRecipe)
        assert scaled.diet_type == "веган"
        assert scaled.ingredients[0].quantity == 1000.0

    def test_str(self):
        recipe = DietaryRecipe("Пицца", "веган", [Ingredient("Мука", 500, "г")])

        assert str(recipe).startswith("[веган] Пицца")
