from math import gcd
class RationalError(ZeroDivisionError):
    def __init__(self, message="Знаменник не може дорівнювати нулю"):
        super().__init__(message)
class RationalValueError(ValueError):
    def __init__(self, message="Некоректні дані"):
        super().__init__(message)
class Rational:
    def __init__(self, n=0, d=1):
        if isinstance(n, Rational):
            self.n = n.n
            self.d = n.d
        elif isinstance(n, str):
            parts = n.split('/')
            if len(parts) != 2:
                raise RationalValueError(
                    "Неправильний формат дробу"
                )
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
        if not isinstance(other, Rational):
            raise RationalValueError(
                "Операція можлива лише з Rational або int"
            )
        n = self.n * other.d + other.n * self.d
        d = self.d * other.d
        return Rational(n, d)
class RationalList:
    def __init__(self):
        self.data = []
    def append(self, value):
        if isinstance(value, int):
            value = Rational(value)
        if not isinstance(value, Rational):
            raise RationalValueError(
                "До списку можна додавати лише Rational або int"
            )
        self.data.append(value)
    def __getitem__(self, index):
        return self.data[index]
    def __setitem__(self, index, value):
        if isinstance(value, int):
            value = Rational(value)
        if not isinstance(value, Rational):
            raise RationalValueError(
                "Елемент повинен бути Rational або int"
            )
        self.data[index] = value
    def __len__(self):
        return len(self.data)
    def __add__(self, other):
        result = RationalList()
        for item in self.data:
            result.append(item)
        if isinstance(other, RationalList):
            for item in other.data:
                result.append(item)
        elif isinstance(other, (Rational, int)):
            result.append(other)
        else:
            raise RationalValueError(
                "Некоректний операнд для +"
            )
        return result
    def __iadd__(self, other):
        if isinstance(other, RationalList):
            for item in other.data:
                self.append(item)
        elif isinstance(other, (Rational, int)):
            self.append(other)
        else:
            raise RationalValueError(
                "Некоректний операнд для +="
            )
        return self
    def __str__(self):
        return "[" + ", ".join(str(x) for x in self.data) + "]"
try:
    rlist = RationalList()
    rlist.append(Rational(1, 2))
    rlist.append(5)
    rlist.append(Rational("3/4"))
    print("Список:", rlist)
    rlist.append("abc")
except RationalValueError as e:
    print("RationalValueError:", e)
except RationalError as e:
    print("RationalError:", e)
except Exception as e:
    print("Інша помилка:", e)