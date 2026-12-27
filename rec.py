def factorial(n: int) -> int:
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def fast_pow(x: float, n: int) -> float:
    if n == 0:
        return 1.0
    if n < 0:
        return 1.0 / fast_pow(x, -n)
    half = fast_pow(x, n // 2)
    return half * half if n % 2 == 0 else half * half * x
