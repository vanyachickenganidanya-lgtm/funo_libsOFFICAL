# Funo Libs — официальный реестр библиотек Funo

Официальный реестр пакетов для [Funo Studio](https://github.com/vanyachickenganidanya-lgtm/funo-studio).
Funo Studio читает `index.json` напрямую из этого репозитория, скачивает пакеты по HTTPS
и проверяет их по SHA-256 перед установкой.

## Структура

```text
funo_libsOFFICAL/
├── index.json                      # реестр: список пакетов и их SHA-256
├── tools/
│   └── build.py                    # сборка .funpkg и генерация index.json
└── packages/
    ├── funo.hello/                 # один пакет = одна папка
    │   ├── manifest.json           # метаданные пакета (источник истины)
    │   ├── src/
    │   │   └── hello.fun           # исходный код Funo
    │   ├── README.md               # документация пакета
    │   └── funo.hello.funpkg       # собранный архив (его скачивает Funo Studio)
    └── ...
```

## Формат `.funpkg`

`.funpkg` — это обычный ZIP-архив с фиксированным внутренним содержимым:

```text
<id>.funpkg  (ZIP)
├── manifest.json     # метаданные пакета (schema, id, name, version, kind, …)
├── src/*.fun         # исходный код библиотеки на Funo
└── README.md         # описание и примеры (необязательно)
```

Архив собирается воспроизводимо (фиксированная дата записей), поэтому повторная
сборка не меняет SHA-256, пока не изменились исходные файлы.

## Библиотеки

| Пакет | Тип | Описание |
| --- | --- | --- |
| `funo.hello` | funo | Пример официальной библиотеки с функцией `greet`. |
| `funo.core` | funo | Базовые помощники: `clamp`, `sign`, `average`, `square`, `cube`, проверки чисел. |
| `funo.math` | funo | Математика: `abs`, `max`, `min`, `gcd`, `factorial`, `fibonacci`, `power`. |
| `funo.strings` | funo | Строки: `upper`, `lower`, `trim`, `length`, `concat`, `join`, `repeat_text`. |
| `funo.minecraft` | minecraft | Адаптер Minecraft: точка входа мода и блок `on start` для Fabric/Forge. |
| `funo.minecraft.fabric` | minecraft | Адаптер Fabric: готовый шаблон мода. |
| `funo.minecraft.forge` | minecraft | Адаптер Forge: готовый шаблон мода. |

Код библиотек `funo.*` написан на Funo и совместим с текущим компилятором
Funo Studio: функции используют только поддерживаемый синтаксис, а блоки с
условиями объявляют тип результата явно (`-> int`, `-> text`), чтобы компилятор
не путал типы.

## Как опубликовать или обновить пакет

1. Создайте папку `packages/<id>/` с `manifest.json`, `src/*.fun` и `README.md`.
   Идентификатор `id` должен соответствовать `^[a-z0-9][a-z0-9._-]{1,80}$`.
2. Запустите сборку:

   ```bash
   python3 tools/build.py
   ```

   Скрипт соберёт `<id>.funpkg`, вычислит SHA-256 и обновит `index.json`.
3. Закоммитьте изменения в ветку `main`.
4. В Funo Studio откройте «Библиотеки» и нажмите «Обновить».

### Проверка вручную

```bash
sha256sum packages/funo.hello/funo.hello.funpkg
```

Полученное значение должно совпадать с полем `sha256` в `index.json`.
Если содержимое пакета поменялось — увеличьте `version` в `manifest.json`
и пересоберите реестр.

## Как Funo Studio проверяет пакет

1. Скачивает `index.json` только по HTTPS с GitHub.
2. Требует корректные `id` и `version` (semver).
3. Перед установкой скачивает `.funpkg` и сверяет SHA-256 с индексом.
4. Записывает версию в `funo.lock` проекта.

> `verified: true` само по себе не делает пакет безопасным: Funo Studio
> дополнительно требует HTTPS и совпадение SHA-256. Полноценные цифровые
> подписи появятся в следующей версии реестра.
