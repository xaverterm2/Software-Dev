class Furniture:
    def __init__(self, material, color):
        self.material = material
        self.color = color

    def describe(self):
        return f"This furniture is made of {self.material} and is {self.color} in color."


class Chair(Furniture):
    def __init__(self, material, color, has_arm_rest):
        super().__init__(material, color)
        self.has_arm_rest = has_arm_rest

    def sit_on(self):
        if self.has_arm_rest:
            return "You can sit comfortably with armrests."
        else:
            return "You can sit on this chair."


class Table(Furniture):
    def __init__(self, material, color, shape):
        super().__init__(material, color)
        self.shape = shape

    def place_items(self):
        return f"You can place items on this {self.shape} shaped table."


wooden_chair = Chair("wood", "brown", True)
glass_table = Table("glass", "transparent", "round")

print(wooden_chair.describe())
print(glass_table.describe())
print(wooden_chair.sit_on())
print(glass_table.place_items())
print(wooden_chair.has_arm_rest)
print(glass_table.shape)