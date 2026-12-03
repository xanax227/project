from fractions import Fraction
import math

a, b = map(int, input().split())
f1, f2 = Fraction(a), Fraction(b)
lcm = abs(f1.numerator * f2.numerator) // math.gcd(f1.numerator, f2.numerator)
print(lcm)