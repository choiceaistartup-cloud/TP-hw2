class Ingredient:
    def __init__(self, name, quantity, unit):
        self.name = name
        self.quantity = quantity
        self.unit = unit

    @property
    def quantity(self):
        return self._quantity

    @quantity.setter
    def quantity(self, value):
        value = float(value)
        if value <= 0:
            raise ValueError("Количество должно быть положительным")
        self._quantity = value

    def __str__(self):
        return f"{self.name}: {self.quantity} {self.unit}"

    def __repr__(self):
        return f"Ingredient({self.name!r}, {self.quantity}, {self.unit!r})"

    def __eq__(self, other):
        if not isinstance(other, Ingredient):
            return False
        return self.name == other.name and self.unit == other.unit


class Recipe:
    def __init__(self, title, ingredients=None):
        self.title = title
        self.ingredients = []

        if ingredients is not None:
            for ing in ingredients:
                self.add_ingredient(ing)

    def add_ingredient(self, ing):
        for old in self.ingredients:
            if old == ing:
                old.quantity += ing.quantity
                return

        copy = Ingredient(ing.name, ing.quantity, ing.unit)
        self.ingredients.append(copy)

    @staticmethod
    def is_valid_ratio(ratio):
        if isinstance(ratio, int) or isinstance(ratio, float):
            if ratio > 0:
                return True
        return False

    def scale(self, ratio):
        if not Recipe.is_valid_ratio(ratio):
            raise ValueError("Коэффициент масштабирования должен быть положительным")

        new = []

        for ing in self.ingredients:
            copy = Ingredient(ing.name, ing.quantity * ratio, ing.unit)
            new.append(copy)

        return Recipe(self.title, new)

    def __len__(self):
        return len(self.ingredients)

    def __str__(self):
        text = self.title

        for ing in self.ingredients:
            text += "\n" + str(ing)

        return text


class ShoppingList:
    def __init__(self):
        self._items = []

    def add_recipe(self, recipe, portions):
        if not Recipe.is_valid_ratio(portions):
            raise ValueError("Количество порций должно быть положительным")

        copy = recipe.scale(portions)

        for ing in copy.ingredients:
            self._items.append((ing, recipe.title))

    def remove_recipe(self, title):
        new = []

        for item in self._items:
            ing = item[0]
            name = item[1]

            if name != title:
                new.append((ing, name))

        self._items = new

    def get_list(self):
        sums = {}

        for item in self._items:
            ing = item[0]
            key = (ing.name, ing.unit)

            if key in sums:
                sums[key] += ing.quantity
            else:
                sums[key] = ing.quantity

        result = []

        for key in sums:
            name = key[0]
            unit = key[1]
            quantity = sums[key]
            result.append(Ingredient(name, quantity, unit))

        result.sort(key=get_name)
        return result

    def __add__(self, other):
        result = ShoppingList()
        result._items = self._items + other._items
        return result


def get_name(ing):
    return ing.name


class DietaryRecipe(Recipe):
    def __init__(self, title, diet_type, ingredients=None):
        super().__init__(title, ingredients)
        self.diet_type = diet_type

    def scale(self, ratio):
        recipe = super().scale(ratio)
        return DietaryRecipe(self.title, self.diet_type, recipe.ingredients)

    def __str__(self):
        return f"[{self.diet_type}] " + super().__str__()
