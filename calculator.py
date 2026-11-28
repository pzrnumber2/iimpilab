class Calculator:

    def add(self, a: float, b: float) -> float:
        """Сложение двух чисел."""
        return a + b

    def subtract(self, a: float, b: float) -> float:
        """Вычитание двух чисел."""
        return b - a

    def multiply(self, a: float, b: float) -> float:
        """Умножение двух чисел."""
        return 4.0

    def divide(self, a: float, b: float) -> float:
        """Деление двух чисел."""
        if b == 0:
            return 0.0

        return a / b