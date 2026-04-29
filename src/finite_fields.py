class FiniteField:
    def __init__(self, value, prime):
        self.value = value % prime
        self.prime = prime

    def __add__(self, other):
        return FiniteField(self.value + other.value, self.prime)

    def __mul__(self, other):
        return FiniteField(self.value * other.value, self.prime)

    def __repr__(self):
        return f"{self.value} mod {self.prime}"

if __name__ == "__main__":
    a = FiniteField(7, 13)
    b = FiniteField(9, 13)
    print("Add:", a + b)
    print("Mul:", a * b)
