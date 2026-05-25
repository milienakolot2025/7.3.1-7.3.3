from math import gcd

class RationalError(ZeroDivisionError):
    def __init__(self, message="Знаменник не може дорівнювати нулю"):
        super().__init__(message)
class Rational:
    def __init__(self, n=0, d=1):
        if isinstance(n, Rational):
            self.n = n.n
            self.d = n.d

        elif isinstance(n, str):
            parts = n.split('/')
            if len(parts) != 2:
                raise ValueError("Неправильний формат дробу")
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
    def __add__(self, other):
        if isinstance(other, int):
            other = Rational(other)
        if isinstance(other, Rational):
            n = self.n * other.d + other.n * self.d
            d = self.d * other.d
            return Rational(n, d)
        raise TypeError("Некоректний тип для додавання")
    def __sub__(self, other):
        if isinstance(other, int):
            other = Rational(other)
        if isinstance(other, Rational):
            n = self.n * other.d - other.n * self.d
            d = self.d * other.d
            return Rational(n, d)
        raise TypeError("Некоректний тип для віднімання")
    def __mul__(self, other):
        if isinstance(other, int):
            other = Rational(other)
        if isinstance(other, Rational):
            n = self.n * other.n
            d = self.d * other.d
            return Rational(n, d)
        raise TypeError("Некоректний тип для множення")
    def __truediv__(self, other):
        if isinstance(other, int):
            other = Rational(other)
        if isinstance(other, Rational):
            if other.n == 0:
                raise ZeroDivisionError("Ділення на нуль")
            n = self.n * other.d
            d = self.d * other.n
            return Rational(n, d)
        raise TypeError("Некоректний тип для ділення")
    def __call__(self):
        return self.n / self.d
    def __getitem__(self, key):
        if key == "n":
            return self.n
        elif key == "d":
            return self.d
        else:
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
    r1 = Rational(4, 8)
    print("r1 =", r1)
    r2 = Rational("3/5")
    print("r2 =", r2)
    r3 = r1 + r2
    print("r1 + r2 =", r3)
    r4 = r1 * 2
    print("r1 * 2 =", r4)
    print("Десятковий дріб:", r1())
    print("Чисельник:", r1["n"])
    print("Знаменник:", r1["d"])
    r1["n"] = 10
    print("Після зміни:", r1)
    r5 = Rational(1, 0)
except RationalError as e:
    print("RationalError:", e)
except Exception as e:
    print("Помилка:", e)