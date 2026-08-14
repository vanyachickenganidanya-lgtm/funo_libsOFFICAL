// Работа со строками. Часть функций использует методы Java напрямую.

fun greet(name) = "Привет, " + name

fun upper(text: text) -> text = text.toUpperCase()

fun lower(text: text) -> text = text.toLowerCase()

fun trim(text: text) -> text = text.trim()

fun length(text: text) -> int = text.length()

fun concat(a: text, b: text) -> text = a + b

fun join(prefix: text, name: text) -> text = prefix + " " + name

fun repeat_text(word: text, times: int) -> text {
    if times < 2 {
        return word
    }
    return word + repeat_text(word, times - 1)
}

fun is_hello(text: text) -> bool = if text == "Hello" then true else false
