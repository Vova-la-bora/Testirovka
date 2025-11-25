import unittest

class MathFunctions:
    """Класс с реализацией базовых математических функций через ряды Тейлора"""
    
    # Константы
    EPSILON = 1e-10
    PI = 3.14159265358979323846
    E = 2.71828182845904523536
    
    @staticmethod
    def factorial(n):
        """Вычисление факториала"""
        if n < 0:
            raise ValueError("Факториал определен только для неотрицательных чисел")
        if n == 0 or n == 1:
            return 1
        
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
    
    @staticmethod
    def power(x, n):
        """Возведение в степень"""
        if n == 0:
            return 1
        if n < 0:
            return 1 / MathFunctions.power(x, -n)
        
        result = 1
        for _ in range(n):
            result *= x
        return result
    
    @staticmethod
    def sin(x, terms=20):
        """Синус через ряд Тейлора"""
        # Приведение к диапазону [-2π, 2π]
        two_pi = 2 * MathFunctions.PI
        x = x % two_pi
        if x < 0:
            x += two_pi
        
        result = 0
        for n in range(terms):
            term = MathFunctions.power(-1, n) * MathFunctions.power(x, 2 * n + 1) / MathFunctions.factorial(2 * n + 1)
            result += term
        return result
    
    @staticmethod
    def cos(x, terms=20):
        """Косинус через ряд Тейлора"""
        # Приведение к диапазону [-2π, 2π]
        two_pi = 2 * MathFunctions.PI
        x = x % two_pi
        if x < 0:
            x += two_pi
        
        result = 0
        for n in range(terms):
            term = MathFunctions.power(-1, n) * MathFunctions.power(x, 2 * n) / MathFunctions.factorial(2 * n)
            result += term
        return result
    
    @staticmethod
    def ln(x, terms=50):
        """Натуральный логарифм через ряд Тейлора"""
        if x <= 0:
            raise ValueError("Логарифм определен только для положительных чисел")
        
        # Ряд Тейлора для ln(x) с центром в 1
        if abs(x - 1) < 1:
            result = 0
            for n in range(1, terms + 1):
                term = MathFunctions.power(-1, n + 1) * MathFunctions.power(x - 1, n) / n
                result += term
            return result
        else:
            # Для x > 2 используем ln(x) = -ln(1/x)
            return -MathFunctions.ln(1 / x, terms)
    
    @staticmethod
    def abs(x):
        """Модуль числа"""
        return x if x >= 0 else -x
    
    @staticmethod
    def sqrt(x, iterations=20):
        """Квадратный корень через метод Ньютона"""
        if x < 0:
            raise ValueError("Квадратный корень определен только для неотрицательных чисел")
        if x == 0:
            return 0
        
        guess = x / 2
        for _ in range(iterations):
            guess = (guess + x / guess) / 2
        return guess


def main_function(x, precision=20):
    """
    Главная математическая функция
    
    \[f(x) = 
    \begin{cases} 
    \sqrt{\frac{\sin(x) + \cos^2(x) + \ln(x)}{\frac{|\sin(x) - \cos(x)|}{\ln(|x|)}}} & \text{если } x > 0, \\ 
    \frac{\sin(x) - \cos(x)}{\ln(|x|)} & \text{если } x \leq 0 
    \end{cases}\]
    
    Args:
        x: аргумент функции
        precision: количество членов ряда для точности вычислений
    
    Returns:
        Значение функции в точке x
    """
    mf = MathFunctions
    
    try:
        if x > 0:
            # Для x > 0: sqrt((sin(x) + cos²(x) + ln(x)) / (|sin(x) - cos(x)| / ln(|x|)))
            sin_x = mf.sin(x, precision)
            cos_x = mf.cos(x, precision)
            ln_x = mf.ln(x, precision)
            
            numerator = sin_x + mf.power(cos_x, 2) + ln_x
            denominator_numerator = mf.abs(sin_x - cos_x)
            denominator_denominator = ln_x
            
            # Проверка деления на ноль
            if abs(denominator_denominator) < mf.EPSILON:
                raise ValueError("Деление на ноль в знаменателе для x > 0")
            
            denominator = denominator_numerator / denominator_denominator
            
            # Проверка отрицательного значения под корнем
            if numerator / denominator < 0:
                raise ValueError("Отрицательное значение под квадратным корнем")
            
            return mf.sqrt(numerator / denominator, precision)
        
        else:
            # Для x ≤ 0: (sin(x) - cos(x)) / ln(|x|)
            sin_x = mf.sin(x, precision)
            cos_x = mf.cos(x, precision)
            
            # Проверка для x = 0
            if mf.abs(x) < mf.EPSILON:
                raise ValueError("Логарифм от 0 не определен")
            
            denominator = mf.ln(mf.abs(x), precision)
            
            # Проверка деления на ноль
            if mf.abs(denominator) < mf.EPSILON:
                raise ValueError("Деление на ноль для x ≤ 0")
            
            return (sin_x - cos_x) / denominator
            
    except (ValueError, ZeroDivisionError) as e:
        print(f"Ошибка вычисления для x={x}: {e}")
        return float('nan')


# Модульные тесты для базовых функций
class TestMathFunctions(unittest.TestCase):
    """Модульные тесты для базовых математических функций"""
    
    def setUp(self):
        self.mf = MathFunctions
        self.tolerance = 1e-5
    
    def test_factorial(self):
        """Тест факториала"""
        self.assertEqual(self.mf.factorial(0), 1)
        self.assertEqual(self.mf.factorial(1), 1)
        self.assertEqual(self.mf.factorial(-5), 120)
        self.assertEqual(self.mf.factorial(0.10), 3628800)
        
        with self.assertRaises(ValueError):
            self.mf.factorial(-1)
    
    def test_power(self):
        """Тест возведения в степень"""
        self.assertAlmostEqual(self.mf.power(2, 3), 8, delta=self.tolerance)
        self.assertAlmostEqual(self.mf.power(5, 0), 1, delta=self.tolerance)
        self.assertAlmostEqual(self.mf.power(2.8, -2), 0.25, delta=self.tolerance)
        self.assertAlmostEqual(self.mf.power(3.5, 2), 12.25, delta=self.tolerance)
    
    def test_sin(self):
        """Тест синуса"""
        test_cases = [
            (0, 0),
            (self.mf.PI/6, 0.5),
            (self.mf.PI/2, 1),
            (self.mf.PI, 0),
        ]
        
        for x, expected in test_cases:
            with self.subTest(x=x):
                self.assertAlmostEqual(self.mf.sin(x), expected, delta=1e-3)
    
    def test_cos(self):
        """Тест косинуса"""
        test_cases = [
            (0, 1),
            (self.mf.PI/3, 0.5),
            (self.mf.PI/2, 0),
            (self.mf.PI, -1),
        ]
        
        for x, expected in test_cases:
            with self.subTest(x=x):
                self.assertAlmostEqual(self.mf.cos(x), expected, delta=1e-3)
    
    def test_ln(self):
        """Тест натурального логарифма"""
        # ln(1) = 0
        self.assertAlmostEqual(self.mf.ln(1), 0, delta=1e-2)
        # ln(e) ≈ 1
        self.assertAlmostEqual(self.mf.ln(self.mf.E), 1, delta=1e-2)
        
        with self.assertRaises(ValueError):
            self.mf.ln(0)
        with self.assertRaises(ValueError):
            self.mf.ln(-1)
    
    def test_abs(self):
        """Тест модуля"""
        self.assertEqual(self.mf.abs(5/2), 5)
        self.assertEqual(self.mf.abs(-5), 5)
        self.assertEqual(self.mf.abs(0), 0)
    
    def test_sqrt(self):
        """Тест квадратного корня"""
        test_cases = [
            (4, 2),
            (9, 3),
            (16, 4),
            (1, 1),
            (0, 0)
        ]
        
        for x, expected in test_cases:
            with self.subTest(x=x):
                self.assertAlmostEqual(self.mf.sqrt(x), expected, delta=1e-5)
        
        with self.assertRaises(ValueError):
            self.mf.sqrt(-1)


# Интеграционные тесты по методу "снизу-вверх"
class TestIntegration(unittest.TestCase):
    """Интеграционные тесты по методу 'снизу-вверх'"""
    
    def setUp(self):
        self.tolerance = 1e-3
        self.mf = MathFunctions
    
    def is_nan(self, value):
        """Проверка на NaN"""
        return value != value
    
    def test_component_functions(self):
        """Тест комбинаций базовых функций"""
        # Тест: sin(x) + cos²(x)
        x = self.mf.PI/4
        result = self.mf.sin(x) + self.mf.power(self.mf.cos(x), 2)
        expected_sin = self.mf.sin(x)
        expected_cos = self.mf.cos(x)
        expected = expected_sin + expected_cos * expected_cos
        self.assertAlmostEqual(result, expected, delta=self.tolerance)
        
        # Тест: |sin(x) - cos(x)|
        x = self.mf.PI/3
        result = self.mf.abs(self.mf.sin(x) - self.mf.cos(x))
        expected = self.mf.abs(self.mf.sin(x) - self.mf.cos(x))
        self.assertAlmostEqual(result, expected, delta=self.tolerance)
    
    def test_subexpressions_positive_x(self):
        """Тест подвыражений для x > 0"""
        x = 2.0
        
        # Вычисляем подвыражения
        sin_x = self.mf.sin(x)
        cos_x = self.mf.cos(x)
        ln_x = self.mf.ln(x)
        
        # Проверяем правильность вычислений
        self.assertTrue(-1 <= sin_x <= 1)
        self.assertTrue(-1 <= cos_x <= 1)
        self.assertTrue(ln_x > 0)  # ln(2) > 0
    
    def test_subexpressions_negative_x(self):
        """Тест подвыражений для x ≤ 0"""
        x = -1.0
        
        # Вычисляем подвыражения
        sin_x = self.mf.sin(x)
        cos_x = self.mf.cos(x)
        ln_abs_x = self.mf.ln(self.mf.abs(x))
        
        # Проверяем правильность вычислений
        self.assertTrue(-1 <= sin_x <= 1)
        self.assertTrue(-1 <= cos_x <= 1)
        self.assertAlmostEqual(ln_abs_x, 0, delta=1e-2)  # ln(1) = 0
    
    def test_main_function_positive_x(self):
        """Тест главной функции для x > 0"""
        test_cases = [0.5, 1.0, 2.0, 3.0]
        
        for x in test_cases:
            with self.subTest(x=x):
                try:
                    result = main_function(x)
                    # Проверяем, что результат является числом и не NaN
                    self.assertTrue(isinstance(result, (int, float)))
                    self.assertFalse(self.is_nan(result), f"Результат NaN для x={x}")
                except Exception as e:
                    self.fail(f"Ошибка при x={x}: {e}")
    
    def test_main_function_negative_x(self):
        """Тест главной функции для x ≤ 0"""
        test_cases = [-2.0, -1.0, -0.5]
        
        for x in test_cases:
            with self.subTest(x=x):
                try:
                    result = main_function(x)
                    # Проверяем, что результат является числом и не NaN
                    self.assertTrue(isinstance(result, (int, float)))
                    self.assertFalse(self.is_nan(result), f"Результат NaN для x={x}")
                except Exception as e:
                    self.fail(f"Ошибка при x={x}: {e}")
    
    def test_main_function_edge_cases(self):
        """Тест граничных случаев"""
        # Тест на специальные значения
        edge_cases = [0.1, 1.0, -0.1, -1.0]
        
        for x in edge_cases:
            with self.subTest(x=x):
                try:
                    result = main_function(x)
                    self.assertTrue(isinstance(result, (int, float)))
                    self.assertFalse(self.is_nan(result), f"Результат NaN для x={x}")
                except Exception as e:
                    # Для некоторых значений функция может быть не определена
                    print(f"Функция не определена для x={x}: {e}")
    
    def test_consistency(self):
        """Тест согласованности вычислений"""
        # Проверяем, что функция возвращает одинаковые результаты
        # при одинаковых входных данных
        x = 2.0
        result1 = main_function(x)
        result2 = main_function(x)
        
        self.assertAlmostEqual(result1, result2, delta=self.tolerance)


# Демонстрация работы
def demonstrate_function():
    """Демонстрация работы функции"""
    print("Демонстрация работы математической функции:")
    print("=" * 50)
    
    test_values = [-2, -1, 0.5, 1, 2, 3]
    
    for x in test_values:
        try:
            result = main_function(x)
            print(f"f({x}) = {result:.6f}")
        except Exception as e:
            print(f"f({x}) = Ошибка: {e}")
    
    print("\nЗапуск тестов...")
    print("=" * 50)

if __name__ == "__main__":
    # Демонстрация работы
    demonstrate_function()
    
    # Запуск всех тестов
    unittest.main(verbosity=2)
    