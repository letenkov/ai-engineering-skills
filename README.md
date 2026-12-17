# ai-engineering-skills

Версия 0.1.0 · Набор из десяти автономных скиллов для Codex.

Скиллы помогают пройти путь от интервью с заказчиком до проверки релиза Java-сервиса с LLM. Для чтения инструкций и проверки комплекта не нужны IDEA, Amplicode MCP, API-ключи или запущенная БД. Для выполнения задач в приложении потребуется его окружение.

## Быстрый старт

Из корня распакованного проекта запустите проверку на Python 3.9+.

```sh
python3 scripts/check.py
```

Чтобы попробовать один скилл, откройте нужное приложение в Codex и укажите полный путь к соответствующему SKILL.md в запросе. Для установки в конкретный проект скопируйте выбранный каталог. Пример для новой установки из корня набора в оболочке bash или zsh.

```sh
target=/absolute/path/to/application
if [ -d "$target" ] && [ ! -e "$target/.agents/skills/spring-jdbc" ]; then
  mkdir -p "$target/.agents/skills" && cp -R skills/spring-jdbc "$target/.agents/skills/"
fi
```

В новой сессии из каталога приложения попробуйте `$spring-jdbc Проверь, что повторный импорт платежа не меняет остаток. Покажи тест, который это доказывает.`

## Каталог

| Скилл | Когда использовать |
| --- | --- |
| [spring-ai](skills/spring-ai/SKILL.md) | Подключение модели через Spring AI в Java и Spring Boot. Используй для настройки провайдера, ChatClient и адаптера модели. |
| [spring-jdbc](skills/spring-jdbc/SKILL.md) | Реализация явного SQL, пакетной записи и транзакций через Spring JDBC, JdbcClient или JdbcTemplate. |
| [flyway-migrations](skills/flyway-migrations/SKILL.md) | Подготовка и ревью версионных миграций Flyway для PostgreSQL, включая обновление заполненной базы. |
| [maven-testing](skills/maven-testing/SKILL.md) | Запуск и диагностика тестов Maven с JUnit, Surefire, Failsafe, JaCoCo и PIT. |
| [testcontainers-postgresql](skills/testcontainers-postgresql/SKILL.md) | Интеграционные тесты Java с реальным PostgreSQL через Testcontainers, Flyway и Spring Boot. |
| [llm-evaluation](skills/llm-evaluation/SKILL.md) | Оценка качества LLM на эталонной выборке, сравнение моделей и промптов, анализ регрессий. |
| [llm-structured-output](skills/llm-structured-output/SKILL.md) | Определение JSON Schema и строгая проверка ответов модели в Java перед использованием в бизнес-логике. |
| [ai-architecture-review](skills/ai-architecture-review/SKILL.md) | Архитектурное ревью AI-системы с проверкой границ доверия, потоков данных и роли модели. |
| [business-requirements-analysis](skills/business-requirements-analysis/SKILL.md) | Разбор бизнес-задачи перед MVP, интервью с заказчиком, определение метрик и проверяемых критериев приёмки. |
| [production-readiness-review](skills/production-readiness-review/SKILL.md) | Проверка готовности сервиса к релизу, операционных рисков, наблюдаемости, восстановления и отката. |

## Проверка на примерах

[Два сценария для пилота](examples/pilots.md) используют синтетические данные. Они не предполагают, что в приложениях уже есть конкретные таблицы или интеграции.

Для сравнения строковых меток по ID выполните команду ниже. Ожидается одно совпадение из трёх. Отсутствие ключа означает пропущенный ответ. Явный отказ кодируйте отдельной строковой меткой.

```sh
python3 skills/llm-evaluation/scripts/score.py examples/gold.json examples/predicted.json
```

Скрипт возвращает 0 при успешном подсчёте независимо от качества, 2 при ошибке входных данных. Порог качества задаётся отдельно для каждого приложения. Сравнение меток не оценивает достоверность свободного текста.

## Разработка

Каждый каталог skills содержит самостоятельный SKILL.md с именем, описанием, инструкцией и контрольным примером. При добавлении скилла обновите каталог и запустите scripts/check.py. Та же команда настроена в GitHub Actions для push и pull request. Автопроверка охватывает структуру и вычисление метрик. Качество работы агента оценивается отдельно на пилотах.
