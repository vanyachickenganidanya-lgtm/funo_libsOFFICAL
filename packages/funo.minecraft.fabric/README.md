# Funo Minecraft Fabric

Адаптер Fabric. При создании мода через Funo Studio будет сгенерирован
Gradle-проект с `fabric.mod.json` и Java-мостом `FunoMain`.

```funo
use minecraft.fabric

mod "funo_fabric" {
    on start {
        println("Funo Fabric-адаптер запущен!")
    }
}
```
