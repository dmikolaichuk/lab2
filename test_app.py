import pytest
from app import Figure, check_positive_number

# 1. Fixture, возвращающая фигуру с длиной 10
@pytest.fixture
def default_figure():
    return Figure("квадрат", 10)

# 2. Тест с использованием fixture
def test_figure_fixture_length(default_figure):
    assert default_figure.get_figure_length == 10

# 3. Параметризованный тест для всех разрешенных фигур
@pytest.mark.parametrize("fig_type", Figure.FIGURES)
def test_allowed_figures(fig_type):
    fig = Figure(fig_type, 5)
    assert fig.type == fig_type

# 4. Проверка исключений (некорректная длина и тип)
def test_invalid_length():
    with pytest.raises(ValueError):
        Figure("квадрат", 0)

def test_invalid_figure_type():
    with pytest.raises(ValueError):
        Figure("круг", 5)

# 5. Маркированные юнит-тесты
@pytest.mark.unit
def test_positive_number():
    assert check_positive_number(5) == "Число 5 корректное."

@pytest.mark.unit
def test_positive_number_exception():
    with pytest.raises(ValueError):
        check_positive_number(-1)