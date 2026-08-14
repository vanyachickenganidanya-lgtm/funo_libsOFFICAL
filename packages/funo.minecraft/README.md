# Funo Minecraft

Точка входа мода и стартовый блок `on start`.

```funo
use minecraft.fabric

mod "funo_adapter" {
    on start {
        println("Funo Minecraft-адаптер запущен!")
    }
}
```

Для Forge замените первую строку на `use minecraft.forge`.
