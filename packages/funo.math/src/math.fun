// Математические функции Funo.

fun abs(n) = if n < 0 then 0 - n else n

fun max(a, b) = if a > b then a else b

fun min(a, b) = if a < b then a else b

fun gcd(a, b) = if b == 0 then a else gcd(b, a % b)

fun factorial(n) = if n < 2 then 1 else n * factorial(n - 1)

fun fibonacci(n) = if n < 2 then n else fibonacci(n - 1) + fibonacci(n - 2)

fun is_even(n: int) -> bool = n % 2 == 0

fun is_odd(n: int) -> bool = n % 2 != 0

fun power(base, exp) {
    if exp < 1 {
        return 1
    }
    return base * power(base, exp - 1)
}
