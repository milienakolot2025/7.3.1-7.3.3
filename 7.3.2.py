from math import gcd
class RationalError(ZeroDivisionError):
    def __init__(self, message="Знаменник не може дорівнювати нулю"):
        super().__init__(message)
class RationalValueError(ValueError):
    def __init__(self, message="Некоректні дані для арифметичної операції"):
        super().__init__(message)
class Rational:
    def __init__(self, n=0, d=1):
        if isinstance(n, Rational):
            self.n = n.n
            self.d = n.d
        elif isinstance(n, str):
            parts = n.split('/')
            if len(parts) != 2:
                raise RationalValueError("Неправильний формат дробу")
            self.n = int(parts[0])
            self.d = int(parts[1])
        else:
            self.n = int(n)
            self.d = int(d)
        if self.d == 0:
            raise RationalError()
        self._reduce()
    def _reduce(self):
        g = gcd(self.n, self.d)
        self.n //= g
        self.d //= g
        if self.d < 0:
            self.n *= -1
            self.d *= -1
    def __str__(self):
        return f"{self.n}/{self.d}"
    def _check_operand(self, other):
        if isinstance(other, int):
            return Rational(other)
        if isinstance(other, Rational):
            return other
        raise RationalValueError(
            "Операції дозволені лише між Rational та int"
        )
    def __add__(self, other):
        other = self._check_operand(other)
        n = self.n * other.d + other.n * self.d
        d = self.d * other.d
        return Rational(n, d)
    def __sub__(self, other):
        other = self._check_operand(other)
        n = self.n * other.d - other.n * self.d
        d = self.d * other.d
        return Rational(n, d)
    def __mul__(self, other):
        other = self._check_operand(other)
        n = self.n * other.n
        d = self.d * other.d
        return Rational(n, d)
    def __truediv__(self, other):
        other = self._check_operand(other)
        if other.n == 0:
            raise RationalError("Ділення на нуль")
        n = self.n * other.d
        d = self.d * other.n
        return Rational(n, d)
    def __call__(self):
        return self.n / self.d
    def __getitem__(self, key):
        if key == "n":
            return self.n
        elif key == "d":
            return self.d
        raise KeyError("Ключ має бути 'n' або 'd'")
    def __setitem__(self, key, value):
        if key == "n":
            self.n = value
        elif key == "d":
            if value == 0:
                raise RationalError()
            self.d = value
        else:
            raise KeyError("Ключ має бути 'n' або 'd'")
        self._reduce()
try:
    r1 = Rational(2, 3)
    r2 = Rational("5/7")
    print("r1 =", r1)
    print("r2 =", r2)
    print("r1 + r2 =", r1 + r2)
    print("r1 * 3 =", r1 * 3)
    print(r1 + "abc")
except RationalValueError as e:
    print("RationalValueError:", e)
except RationalError as e:
    print("RationalError:", e)
except Exception as e:
    print("Інша помилка:", e)