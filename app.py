class Figure:
    FIGURES = ["квадрат", "прямоугольник", "треугольник"]

    def __init__(self, figure_type: str, length: float):
        if length <= 0:
            raise ValueError("Длина должна быть больше нуля")
        if figure_type not in self.FIGURES:
            raise ValueError("Неизвестный тип фигуры")
        self.type = figure_type
        self.length = length

    @property
    def get_figure_length(self):
        return self.length


def check_positive_number(number):
    if number <= 0:
        raise ValueError("Число должно быть больше нуля!")
    return f"Число {number} корректное."