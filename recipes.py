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


class DietaryRecipe(Recipe):
    def __init__(self, title, diet_type, ingredients=None):
        super().__init__(title, ingredients)
        self.diet_type = diet_type

    def scale(self, ratio):
        recipe = super().scale(ratio)
        return DietaryRecipe(self.title, self.diet_type, recipe.ingredients)

    def __str__(self):
        return f"[{self.diet_type}] " + super().__str__()
