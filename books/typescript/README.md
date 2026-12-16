[Все книги](../../README.md) · [Прогресс](../../PROGRESS.md)

# TypeScript. Система типов, компиляция и проектирование приложений

Какие гарантии исчезают после компиляции и как сохранить контракт приложения на границе с внешними данными?

Утверждённый план из 8 разделов и 30 глав. Начинаем после [JavaScript](../javascript/README.md). Возвращаемся к прототипам, модулям и асинхронности, когда они помогают объяснить поведение TypeScript. Главный эксперимент книги — сопоставить вывод компилятора, сгенерированный JavaScript и поведение программы при выполнении.

**Разделы**

- [I. Фундаментальные основы](#i-фундаментальные-основы)
- [II. Базовая система типов](#ii-базовая-система-типов)
- [III. Проектирование структур данных и ООП](#iii-проектирование-структур-данных-и-ооп)
- [IV. Продвинутая система типов](#iv-продвинутая-система-типов)
- [V. Теория совместимости типов](#v-теория-совместимости-типов)
- [VI. Модули, компиляция и Runtime](#vi-модули,-компиляция-и-runtime)
- [VII. Прикладная разработка](#vii-прикладная-разработка)
- [VIII. Итоговая практика](#viii-итоговая-практика)

## I. Фундаментальные основы

- [ ] 001 · История и философия TypeScript

  Масштабирование JavaScript, история и цели языка, надмножество JavaScript. Статическая и динамическая, сильная и слабая типизация. Nominal и Structural Typing, Soundness, Compile Time и Runtime. Сравнение с PHP, Java, Go и C#.

- [ ] 002 · Как работает TypeScript под капотом

  Транспиляция в `tsc`. Scanner, Parser, AST, Binder, символы, Type Checker и Emitter. Type Erasure, конструкции с runtime-кодом, Source Maps и генерация JS при ошибках типов.

- [ ] 003 · Окружение и конфигурация проекта

  Установка, `tsconfig.json`, target, module, moduleResolution, lib, strict и его флаги, noUncheckedIndexedAccess, exactOptionalPropertyTypes, noEmit, noEmitOnError, isolatedModules, verbatimModuleSyntax. Incremental Compilation, Project References, браузер и Node.js.


**Практика и проверка.** Исследовать AST через Compiler API и написать транспилятор для подмножества языка. Сравнить вывод с tsc и проверить, при каких настройках ошибка типов блокирует генерацию JS.

## II. Базовая система типов

- [ ] 004 · Фундаментальные типы данных

  Примитивы, `object`, `Object`, `{}`, null, undefined, void, any, unknown и never. Литералы, nullable-типы, массивы, кортежи, mutable и readonly.

- [ ] 005 · Математические основы системы типов

  Типы как множества значений, подмножества и подтипы, Union и Intersection, Top и Bottom, логика и алгебра типов. Пересечение объектов и противоречивых ограничений.

- [ ] 006 · Вывод типов — Type Inference

  Аннотации, Contextual Typing, Type Widening и Literal Widening, Best Common Type, const, as const, satisfies, Type Assertions и Non-null Assertion.

- [ ] 007 · Сужение типов — Type Narrowing

  Control Flow Analysis, typeof, instanceof, in, равенство и truthiness. Type Guards, Type Predicates, Assertion Functions, Discriminated Unions, Exhaustiveness Checking и ограничения анализа.


**Практика и проверка.** Вычислить объединение и пересечение типов `1 | 2 | 3` и `2 | 3 | 4`, сверить с компилятором. Добавить состояние запроса и получить ошибку в необновлённом обработчике через never.

## III. Проектирование структур данных и ООП

- [ ] 008 · Объекты, интерфейсы и псевдонимы типов

  Object Types, interface и type, наследование и пересечение, optional и readonly, Index Signatures, Declaration Merging, Excess Property Checks и структурная совместимость. DTO, отсутствие поля и явный undefined.

- [ ] 009 · Типизация функций

  Function Types, Call и Construct Signatures, optional, default и rest-параметры, перегрузки, callbacks, this, функции высшего порядка, void и совместимость сигнатур.

- [ ] 010 · Объектно-ориентированное программирование

  Прототипы JS, классы и абстрактные методы, implements и extends, public, protected, private и #private, Parameter Properties, static, getters и setters, override. Типы экземпляра и конструктора, Mixins, композиция и границы наследования.

- [ ] 011 · Перечисления и моделирование предметной области

  Numeric, String и Const Enums, Reverse Mapping, объединения литералов и объекты as const. Branded Types, номинальная типизация, Value Objects и бизнес-инварианты.


**Практика и проверка.** Сравнить JS для классов и перечислений при разных target. Разделить UserId и InvoiceId так, чтобы компилятор отклонял перепутанные аргументы. Проверить, что остаётся от бренда в JS.

## IV. Продвинутая система типов

- [ ] 012 · Generics — обобщённое программирование

  Полиморфизм и переиспользование функций, интерфейсов и классов. Несколько параметров, зависимости, ограничения, значения по умолчанию, вывод и const-параметры. Runtime и сравнение с Java, C#, Go и PHPDoc.

- [ ] 013 · Операторы работы с типами

  keyof, typeof в позиции типа, Indexed Access Types, T[K], элементы массивов и вложенные свойства.

- [ ] 014 · Mapped Types

  Итерация по ключам, модификаторы, Key Remapping, фильтрация, производные DTO и рекурсивные преобразования.

- [ ] 015 · Conditional Types

  Роли extends, дистрибутивность и управление ею, infer, извлечение типов, вложенные условия и рекурсия.

- [ ] 016 · Template Literal Types

  Комбинации строк, Intrinsic String Manipulation Types, разбор маршрутов, генерация имён событий и методов.

- [ ] 017 · Utility Types

  Самостоятельная реализация Partial, Required, Readonly, Record, Pick, Omit, Exclude, Extract, NonNullable, Parameters, ReturnType, InstanceType и Awaited.

- [ ] 018 · Программирование на уровне типов — Type-Level Programming

  Рекурсия, Variadic Tuple Types, арифметика через длину кортежей, логика и сравнение типов. DeepReadonly, DeepPartial и пути к полям. Пределы глубины, стоимость вычислений и чрезмерная сложность.


**Практика и проверка.** Реализовать Repository, Collection, Result и API Client. Для `RouteParams<'/users/:userId/invoices/:invoiceId'>` получить два строковых поля userId и invoiceId. Проверить отсутствие лишних ключей и сравнить свои Utility Types со стандартными.

## V. Теория совместимости типов

- [ ] 019 · Подтипизация и вариативность

  Subtyping и Assignability. Covariance, Contravariance, Invariance и Bivariance для аргументов, результатов и коллекций. strictFunctionTypes, Variance Annotations и принцип подстановки Лисков.

- [ ] 020 · Ограничения и небезопасность системы типов

  Unsoundness, изменяемые массивы, нарушение предположений Narrowing, assertions и двойные приведения, распространение any, индексы, ошибочные декларации библиотек и границы структурной типизации.


**Практика и проверка.** Передать Dog[] как Animal[], попытаться добавить Cat и проследить последствия. Повторить с readonly-параметром и объяснить, какую операцию теперь отклоняет компилятор.

## VI. Модули, компиляция и Runtime

- [ ] 021 · Модульная система

  Повторение CommonJS и ES Modules. Пространства типов и значений, import type и export type, Module Resolution, Path Aliases, Barrel Files, циклические зависимости, Namespaces, Node.js и сборщики.

- [ ] 022 · Declaration Files

  Файлы .d.ts, Ambient Declarations, declare, DefinitelyTyped и @types. Module и Global Augmentation, расширение Express Request и Response, типизация JS-библиотек, генерация и публикация деклараций.

- [ ] 023 · Декораторы и метапрограммирование

  История, стандартные и Legacy Decorators для классов, методов и полей. Порядок выполнения, Metadata, reflect-metadata, emitDecoratorMetadata, ограничения Runtime Reflection. Сравнение с PHP Attributes и Reflection API.

- [ ] 024 · Сборка и выполнение TypeScript

  Проверка типов и транспиляция. tsc, Babel, SWC, esbuild, Vite, tsx, ts-node и Node.js. Type Stripping, Downlevel Compilation, вспомогательный код, Tree Shaking, Source Maps, отладка и скорость сборки.


**Практика и проверка.** Собрать DI-контейнер и обработать один проект разными инструментами. Сопоставить JS, диагностику типов и время сборки. Проверить по Source Map, что отладчик указывает на исходную строку.

## VII. Прикладная разработка

- [ ] 025 · Типизация асинхронного кода

  `Promise<T>`, async/await, `Awaited<T>`, Promise.all, асинхронные итераторы, события и Event Emitters. Ошибки как unknown и `Result<T, E>`.

- [ ] 026 · Runtime Validation

  Границы доверия, HTTP и JSON, ручные проверки, Type Guards, схемы, Zod и альтернативы. Schema First и Type First, генерация типов, сериализация и десериализация, контракты frontend и backend, OpenAPI и генерация клиентов.

- [ ] 027 · Архитектура типобезопасных приложений

  Публичные контракты, DTO, Entities, Value Objects, Repository, Dependency Injection. Command Bus, Query Bus и Event Bus. Управление состоянием, конечные автоматы, Make Illegal States Unrepresentable и границы Domain, Application и Infrastructure.

- [ ] 028 · Тестирование типов

  Runtime Tests и Type Tests, @ts-expect-error и @ts-ignore, равенство и вывод типов, tsd, expectTypeOf, регрессии публичных контрактов и CI/CD.

- [ ] 029 · Best Practices и антипаттерны

  Злоупотребления any, as и Generics, лишние абстракции, сложность и дублирование типов, потеря информации. Читаемые ошибки, производительность Type Checker, организация проекта, миграция с JS, ESLint, Code Review и строгая типизация при разработке с ИИ.


**Практика и проверка.** Принять JSON как unknown. Пропустить корректный объект, отклонить отсутствующее поле и неверный тип. Проверить в CI, что изменение контракта обнаруживают тесты типов, а ошибочные данные выявляет runtime-валидатор.

## VIII. Итоговая практика

- [ ] 030 · Создание собственной типобезопасной библиотеки

  Мини-фреймворк HTTP API. Router с выводом параметров из URL, Middleware, Runtime Validation, DI-контейнер, Event Bus, Result, вывод типов запросов и ответов, HTTP Client, генерация .d.ts, тесты типов и сборка npm-пакета.


**Практика и проверка.** Установить пакет в отдельный проект. Для GET `/users/:userId/invoices/:invoiceId` обработчик получает оба параметра без ручной аннотации, клиент выводит тип ответа. Ошибочный ключ выявляется при компиляции, некорректный запрос отклоняется до вызова обработчика.
