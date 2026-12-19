# ai-engineering-skills

В рабочей ветке 16 автономных скиллов для Codex. Текущая версия проекта — 0.1.1.

Скиллы помогают пройти путь от интервью с заказчиком до проверки релиза Java-сервиса с LLM. Для чтения инструкций и проверки комплекта не нужны IDEA, Amplicode MCP, API-ключи или запущенная БД. Для выполнения задач в приложении потребуется его окружение.

## Быстрый старт

Из корня распакованного проекта запустите проверку на Python 3.9+.

```sh
python3 scripts/check.py
```

1. Выберите [способ подключения](docs/usage.md) для одного запроса, одного приложения или всех своих проектов.
2. Откройте приложение в Codex и скопируйте запрос из [14 практических кейсов](examples/cases.md). Начните с RR-02 для повторного платежа или DM-02 для проверки прав доступа. Для проверки безопасности LLM выберите SAF-01–SAF-06.
3. Сверьте ответ с критериями. Для сравнения со скиллом и без него используйте [методику](docs/evaluation.md) и [шаблон отчёта](templates/run.md).

## Как устроен проект

| Задача | Материал |
| --- | --- |
| Задать постоянные правила в приложении | [Шаблон AGENTS.md](templates/AGENTS.example.md) |
| Описать новую задачу для агента | [Шаблон кейса](templates/case.md) |
| Выбрать следующую итерацию | [Дорожная карта до 1.0.0](ROADMAP.md) |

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
| [llm-input-guardrails](skills/llm-input-guardrails/SKILL.md) | Проектирование и проверка входных guardrails LLM: недоверенные промпты, prompt injection, чувствительные данные, лимиты и правила отказа до вызова модели. |
| [llm-output-guardrails](skills/llm-output-guardrails/SKILL.md) | Проектирование и проверка выходных guardrails LLM перед выдачей, стримингом или сохранением ответа: утечки, запрещённый контент, безопасные отказы и fallback. |
| [llm-grounding-validation](skills/llm-grounding-validation/SKILL.md) | Проверка grounding в RAG и AI-приложениях: авторитетные источники, доступ, цитаты, версии документов, подтверждение утверждений и явное отсутствие доказательств. |
| [llm-hallucination-detection](skills/llm-hallucination-detection/SKILL.md) | Диагностика, измерение и снижение галлюцинаций LLM: атомарные утверждения, категоризация ошибок, проверка фактологии, калибровка отказов и регрессионные тесты. |
| [llm-tool-safety](skills/llm-tool-safety/SKILL.md) | Защита вызовов инструментов LLM и AI-агентов: проверка схемы аргументов, авторизации, бизнес-инвариантов, подтверждений, идемпотентности и побочных эффектов. |
| [spring-ai-advisors](skills/spring-ai-advisors/SKILL.md) | Архитектура и реализация цепочки Spring AI ChatClient Advisors: входные и выходные guardrails, порядок выполнения, CallAdvisor и StreamAdvisor, отказ и тестирование. |

## Проверка на примерах

[Сценарии и результаты пилотов](examples/pilots.md) используют синтетические данные. Они не предполагают, что в приложениях уже есть конкретные таблицы или интеграции.

Для сравнения строковых меток по ID выполните команду ниже. Ожидается одно совпадение из трёх. Отсутствие ключа означает пропущенный ответ. Явный отказ кодируйте отдельной строковой меткой.

```sh
python3 skills/llm-evaluation/scripts/score.py examples/gold.json examples/predicted.json
```

Скрипт возвращает 0 при успешном подсчёте независимо от качества, 2 при ошибке входных данных. Порог качества задаётся отдельно для каждого приложения. Сравнение меток не оценивает достоверность свободного текста.

## Разработка

Каждый каталог skills содержит самостоятельный SKILL.md с именем, описанием, инструкцией и контрольным примером. При добавлении скилла обновите каталог и запустите scripts/check.py. Та же команда настроена в GitHub Actions для push и pull request. Автопроверка охватывает структуру, локальные ссылки, имена скиллов в примерах и вычисление метрик. Качество работы агента оценивается отдельно на пилотах.
