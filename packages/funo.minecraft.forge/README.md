# Funo Minecraft Forge

Адаптер Forge. При создании мода через Funo Studio будет сгенерирован
Gradle-проект с `mods.toml` и Java-мостом `FunoMain`.

```funo
use minecraft.forge

mod "funo_forge" {
    on start {
        println("Funo Forge-адаптер запущен!")
    }
}
```
