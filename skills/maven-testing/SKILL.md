---
name: maven-testing
description: "Запуск и диагностика тестов Maven с JUnit, Surefire, Failsafe, JaCoCo и PIT."
---

# maven-testing

1. Найди корневой pom.xml, wrapper, toolchains и активные профили CI. Сопоставь модули, includes/excludes, skip-флаги и привязки плагинов к lifecycle. Используй ./mvnw при наличии, иначе mvn.

2. Для локализации запусти test -Dtest=ClassName. Для Failsafe с настроенными фазами используй verify -Dit.test=ClassNameIT. Учитывай зависимости реактора и побочные действия профилей. Для итоговой проверки запусти штатную сборку без фильтров.

3. Сверь свежие target/surefire-reports и target/failsafe-reports с ожидаемыми классами. Раздели ошибки инфраструктуры, компиляции и assertion failures. Укажи число выполненных и пропущенных тестов.

4. При запросе покрытия проверь подключение агента JaCoCo и argLine. Для PIT сузь targetClasses до изменённого домена и разбери выживший мутант конкретным граничным тестом.

## Контрольный пример

mvn test успешен, но PaymentIT отсутствует в отчётах.

Проверь binding Failsafe, профиль и шаблон имени. Подтверди выполнение PaymentIT свежим XML после verify.
