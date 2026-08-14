// Базовые помощники Funo.

fun identity(value) = value

fun clamp(value, low, high) -> int {
    if value < low {
        return low
    }
    if value > high {
        return high
    }
    return value
}

fun sign(value) -> int {
    if value < 0 {
        return 0 - 1
    }
    if value > 0 {
        return 1
    }
    return 0
}

fun is_positive(value) = if value > 0 then true else false

fun is_negative(value) = if value < 0 then true else false

fun is_zero(value) = if value == 0 then true else false

fun average(a, b) = (a + b) / 2

fun square(n) = n * n

fun cube(n) = n * n * n
