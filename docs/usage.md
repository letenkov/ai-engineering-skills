# Подключение и первый запуск

Команды выполняются из корня ai-engineering-skills в bash или zsh. Выберите один способ. Для пробного запуска достаточно первого.

## Один запрос без установки

Выполните `pwd` в корне набора. В сессии Codex с доступом к обоим каталогам замените <путь> результатом команды.

```text
Прочитай <путь>/skills/ai-architecture-review/SKILL.md и используй его
для анализа одного запроса от REST API до записи в БД.
Покажи файлы и методы, где проверяются права. Код не меняй.
```

## Только для одного приложения

В переменной target укажите корень приложения. Команда копирует два скилла для кейса DM-02 и пропускает существующие каталоги. Копии обновляются отдельно от библиотеки.

```sh
target=/absolute/path/to/application
if [ -d "$target" ]; then
  for name in ai-architecture-review llm-structured-output; do
    dest="$target/.agents/skills/$name"
    if [ ! -e "$dest" ] && [ ! -L "$dest" ]; then
      mkdir -p "$target/.agents/skills" && cp -R "skills/$name" "$dest"
    fi
  done
fi
```

### Установка одного скилла spring-jdbc

Для установки в конкретный проект скопируйте выбранный каталог. Пример для новой установки из корня набора в оболочке bash или zsh.

```sh
target=/absolute/path/to/application
if [ -d "$target" ] && [ ! -e "$target/.agents/skills/spring-jdbc" ] && [ ! -L "$target/.agents/skills/spring-jdbc" ]; then
  mkdir -p "$target/.agents/skills" && cp -R skills/spring-jdbc "$target/.agents/skills/"
fi
```

В новой сессии из каталога приложения попробуйте `$spring-jdbc Проверь, что повторный импорт платежа не меняет остаток. Покажи тест, который это доказывает.`

## Для всех проектов текущего пользователя

Храните набор в постоянном каталоге. При перемещении исходников ссылки перестанут работать. Изменения в библиотеке сразу видны по ссылкам. Команды пропускают существующие имена, включая повреждённые ссылки.

```sh
mkdir -p "$HOME/.agents/skills"
for src in "$PWD"/skills/*; do
  [ -f "$src/SKILL.md" ] || continue
  dest="$HOME/.agents/skills/${src##*/}"
  if [ ! -e "$dest" ] && [ ! -L "$dest" ]; then
    ln -s "$src" "$dest"
  else
    printf 'Пропущено %s\n' "$dest"
  fi
done
ls -l "$HOME/.agents/skills"
```

Чтобы отключить именно эти ссылки, выполните из того же каталога следующее.

```sh
for src in "$PWD"/skills/*; do
  dest="$HOME/.agents/skills/${src##*/}"
  if [ -L "$dest" ] && [ "$(readlink "$dest")" = "$src" ]; then
    unlink "$dest"
  fi
done
```

## Рабочий процесс

1. Откройте приложение в Codex. В CLI наберите `/skills` или `$` и найдите имя. Если список не обновился, перезапустите Codex.
2. Скопируйте запрос из [каталога](../examples/cases.md). Для воспроизводимости указывайте скиллы явно. Автоматический выбор можно проверить отдельным прогоном.
3. Сравните результат с критериями под запросом. Запишите доказательства в [отчёт](../templates/run.md).
4. Для постоянного использования перенесите подходящие пункты [шаблона](../templates/AGENTS.example.md) в AGENTS.md приложения. Сохраните его текущие правила и удалите ссылки на неподключённые скиллы.

## Как добавить свой кейс

Скопируйте [шаблон](../templates/case.md) в examples, присвойте уникальный ID и добавьте ссылку в [каталог](../examples/cases.md). Запишите критерии отдельно от запроса. Для новой функции добавьте строку в [план](../ROADMAP.md). Выполните `python3 scripts/check.py` из корня библиотеки.

[Документация OpenAI по скиллам](https://developers.openai.com/codex/skills/)
