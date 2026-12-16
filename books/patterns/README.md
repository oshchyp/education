[Все книги](../../README.md) · [Прогресс](../../PROGRESS.md)

# Паттерны проектирования

Как распределять ответственность в монолите и выбирать решения, которые упрощают конкретные изменения? Сквозной пример — расчёт комиссий и формирование инвойсов на PHP 8.2+, Symfony и Doctrine.

План утверждён. Отметка у главы означает публикацию.

**Разделы**

- [I. Фундамент проектирования и SOLID](#i-фундамент-проектирования-и-solid)
- [II. GRASP и распределение ответственности](#ii-grasp-и-распределение-ответственности)
- [III. Порождающие паттерны GoF](#iii-порождающие-паттерны-gof)
- [IV. Структурные паттерны GoF](#iv-структурные-паттерны-gof)
- [V. Поведенческие паттерны GoF](#v-поведенческие-паттерны-gof)
- [VI. Объектные паттерны и идиомы за пределами GoF](#vi-объектные-паттерны-и-идиомы-за-пределами-gof)
- [VII. Управление зависимостями](#vii-управление-зависимостями)
- [VIII. Паттерны корпоративных приложений](#viii-паттерны-корпоративных-приложений)
- [IX. Прикладные паттерны современного backend](#ix-прикладные-паттерны-современного-backend)
- [X. Архитектурные паттерны и стили](#x-архитектурные-паттерны-и-стили)
- [XI. Антипаттерны и признаки проблем в коде](#xi-антипаттерны-и-признаки-проблем-в-коде)
- [XII. Рефакторинг к паттернам](#xii-рефакторинг-к-паттернам)
- [XIII. Итоговый практический проект](#xiii-итоговый-практический-проект)

**Как изучаем паттерн**

Начинаем с истории задачи и простого кода. Меняем требования, предлагаем собственное решение и сравниваем с каноническим. Разбираем UML, пишем минимальную реализацию, исследуем примеры в библиотеках. Сравниваем альтернативы по сложности, памяти, производительности и тестируемости. На ревью объясняем, что станет проще или сложнее, если убрать паттерн.

GRASP, GoF, объектные и прикладные паттерны разбираем подробно. Архитектурные подходы изучаем концептуально на примерах монолита. Обзорно рассмотрим интеграцию (Message Router, Outbox), конкурентность (Worker Pool, Producer–Consumer, Reactor) и распределённые системы (Saga, Circuit Breaker, Bulkhead). По каждой смежной теме решим, достаточно ли обзора, есть ли уже отдельный курс или стоит выделить книгу либо отложить углубление.

## I. Фундамент проектирования и SOLID

- [ ] 001 · От Кристофера Александера к Gang of Four
- [ ] 002 · Устройство паттерна и контекст применения
- [ ] 003 · Essential и Accidental Complexity
- [ ] 004 · Cohesion и Coupling
- [ ] 005 · Инкапсуляция и Information Hiding
- [ ] 006 · Абстракция и полиморфизм
- [ ] 007 · Композиция, агрегация, наследование и делегирование
- [ ] 008 · Композиция или наследование
- [ ] 009 · Программирование на уровне интерфейсов
- [ ] 010 · Инкапсуляция изменчивости
- [ ] 011 · SOLID и ограничения принципов
- [ ] 012 · DRY, KISS, YAGNI, Law of Demeter и Tell Don’t Ask
- [ ] 013 · Цена абстракций и преждевременное проектирование
- [ ] 014 · UML для классов, последовательностей и состояний

**Практика.** Добавить второй тариф через наследование и композицию. Показать на диаграмме, какие классы затронет третий тариф.

## II. GRASP и распределение ответственности

- [ ] 015 · Information Expert
- [ ] 016 · Creator
- [ ] 017 · Controller
- [ ] 018 · Low Coupling
- [ ] 019 · High Cohesion
- [ ] 020 · Polymorphism
- [ ] 021 · Pure Fabrication
- [ ] 022 · Indirection
- [ ] 023 · Protected Variations

**Практика.** Распределить расчёт комиссии, создание строки счёта и координацию операции между объектами. Для каждого решения назвать необходимые данные и показать, какие зависимости появятся.

## III. Порождающие паттерны GoF

- [ ] 024 · Factory Method
- [ ] 025 · Abstract Factory
- [ ] 026 · Builder
- [ ] 027 · Prototype
- [ ] 028 · Singleton
- [ ] 029 · Сравнение порождающих паттернов

**Практика.** Создать калькуляторы CPA, CPL, CRG и EPL. Проверить невозможность создания некорректного правила и отсутствие переноса данных между запросами в RoadRunner. Сравнить Singleton с shared-сервисом Symfony.

## IV. Структурные паттерны GoF

- [ ] 030 · Adapter
- [ ] 031 · Bridge
- [ ] 032 · Composite
- [ ] 033 · Decorator
- [ ] 034 · Facade
- [ ] 035 · Flyweight
- [ ] 036 · Proxy
- [ ] 037 · Сравнение структурных паттернов

**Практика.** Адаптировать внешний источник ставок, добавить метрики и отложенную загрузку. По журналу вызовов объяснить различия Adapter, Decorator и Proxy. Измерить расход памяти с Flyweight и без него.

## V. Поведенческие паттерны GoF

- [ ] 038 · Strategy
- [ ] 039 · State
- [ ] 040 · Template Method
- [ ] 041 · Chain of Responsibility
- [ ] 042 · Command
- [ ] 043 · Observer
- [ ] 044 · Mediator
- [ ] 045 · Iterator
- [ ] 046 · Memento
- [ ] 047 · Visitor
- [ ] 048 · Interpreter
- [ ] 049 · Сравнение поведенческих паттернов

**Практика.** Сравнить выбор скидки через Strategy и переходы заказа через State. Реализовать Rule Engine для выражения (country = UA OR country = PL) AND language = en AND clicks > 100. Проверить приоритет операций и границу 100/101.

## VI. Объектные паттерны и идиомы за пределами GoF

- [ ] 050 · Simple Factory
- [ ] 051 · Static Factory Method и Named Constructor
- [ ] 052 · Object Pool
- [ ] 053 · Lazy Initialization
- [ ] 054 · Null Object
- [ ] 055 · Special Case
- [ ] 056 · Specification
- [ ] 057 · Composite Specification
- [ ] 058 · Value Object
- [ ] 059 · Immutable Object
- [ ] 060 · Parameter Object
- [ ] 061 · Data Transfer Object
- [ ] 062 · Mapper и Assembler
- [ ] 063 · Fluent Interface
- [ ] 064 · Registry
- [ ] 065 · Pipeline и Pipes and Filters
- [ ] 066 · Middleware
- [ ] 067 · Result и Either
- [ ] 068 · Option и Maybe
- [ ] 069 · Guard Clauses
- [ ] 070 · Policy Object
- [ ] 071 · Business Rules Objects

**Практика.** Выполнить одну спецификацию в памяти и через SQL. Сравнить выборки на одинаковых данных, включая NULL. Выявить расхождения семантики и изолировать Doctrine от бизнес-правил.

## VII. Управление зависимостями

- [ ] 072 · Граф зависимостей
- [ ] 073 · Inversion of Control
- [ ] 074 · Dependency Injection
- [ ] 075 · Constructor, Setter и Method Injection
- [ ] 076 · Различия DIP и DI
- [ ] 077 · Service Locator
- [ ] 078 · Dependency Injection Container
- [ ] 079 · Composition Root
- [ ] 080 · Жизненный цикл и Scopes
- [ ] 081 · Циклические зависимости
- [ ] 082 · Lazy Services и Proxy
- [ ] 083 · Autowiring, Autoconfiguration и Service Tags
- [ ] 084 · Компиляция контейнера

**Практика.** Написать DI Container с Reflection, фабриками, привязкой интерфейсов и декораторами. Проверить идентичность shared-объектов, диагностику цикла и эквивалентность графа после компиляции в PHP.

## VIII. Паттерны корпоративных приложений

- [ ] 085 · Transaction Script
- [ ] 086 · Domain Model
- [ ] 087 · Table Module
- [ ] 088 · Service Layer
- [ ] 089 · Anemic и Rich Domain Model
- [ ] 090 · Table Data Gateway
- [ ] 091 · Row Data Gateway
- [ ] 092 · Active Record
- [ ] 093 · Data Mapper
- [ ] 094 · Repository
- [ ] 095 · Data Access Object
- [ ] 096 · Query Object
- [ ] 097 · Criteria Object
- [ ] 098 · Object-Relational Impedance Mismatch
- [ ] 099 · Identity Map
- [ ] 100 · Unit of Work
- [ ] 101 · Lazy Load
- [ ] 102 · Identity Field
- [ ] 103 · Foreign Key Mapping и Association Table Mapping
- [ ] 104 · Embedded Value
- [ ] 105 · Single Table Inheritance
- [ ] 106 · Class Table Inheritance
- [ ] 107 · Concrete Table Inheritance
- [ ] 108 · Optimistic Offline Lock
- [ ] 109 · Pessimistic Offline Lock
- [ ] 110 · Coarse-Grained Lock
- [ ] 111 · Implicit Lock

**Практика.** Собрать мини-ORM с Data Mapper, Identity Map и Unit of Work. Повторное чтение внутри одной сессии должно вернуть тот же экземпляр, второй flush без изменений не должен выполнять UPDATE. Воспроизвести конфликт двух редакций.

## IX. Прикладные паттерны современного backend

- [ ] 112 · Application Service и Use Case
- [ ] 113 · Command Handler и Query Handler
- [ ] 114 · Command Bus и Query Bus
- [ ] 115 · Domain Events
- [ ] 116 · Event Dispatcher
- [ ] 117 · Event Subscriber и Event Listener
- [ ] 118 · Transactional Decorator
- [ ] 119 · Cache-Aside
- [ ] 120 · Read-Through и Write-Through Cache
- [ ] 121 · Memoization
- [ ] 122 · Idempotency
- [ ] 123 · Offset и Cursor Pagination
- [ ] 124 · Batching и Data Loader
- [ ] 125 · Snapshot
- [ ] 126 · Audit Log и Change Tracking
- [ ] 127 · Soft Delete
- [ ] 128 · Feature Flags
- [ ] 129 · Границы зависимостей и Anti-Corruption Layer

**Практика.** Повторить запрос на расчёт с тем же ключом идемпотентности. Проверить единственность начисления, согласованность кеша и историю изменений после отката транзакции.

## X. Архитектурные паттерны и стили

- [ ] 130 · Границы объектного и архитектурного проектирования
- [ ] 131 · Layered Architecture
- [ ] 132 · N-Tier Architecture
- [ ] 133 · MVC, MVP и MVVM
- [ ] 134 · Hexagonal Architecture и Ports and Adapters
- [ ] 135 · Onion Architecture
- [ ] 136 · Clean Architecture
- [ ] 137 · Vertical Slice Architecture
- [ ] 138 · Modular Monolith
- [ ] 139 · Microkernel и Plugin Architecture
- [ ] 140 · Event-Driven Architecture в монолите
- [ ] 141 · Domain-Driven Design
- [ ] 142 · CQRS
- [ ] 143 · Event Sourcing
- [ ] 144 · Совместимость подходов

**Практика.** Нарисовать две схемы одного модуля расчётов. Отдельно обозначить зависимости исходного кода и порядок вызовов. Показать, как заменить хранилище и где проходит граница транзакции.

## XI. Антипаттерны и признаки проблем в коде

- [ ] 145 · God Object и God Service
- [ ] 146 · Spaghetti Code
- [ ] 147 · Big Ball of Mud
- [ ] 148 · Golden Hammer
- [ ] 149 · Pattern Mania
- [ ] 150 · Overengineering
- [ ] 151 · Premature Abstraction
- [ ] 152 · Speculative Generality
- [ ] 153 · Interface Explosion
- [ ] 154 · Leaky Abstractions
- [ ] 155 · Primitive Obsession
- [ ] 156 · Feature Envy
- [ ] 157 · Shotgun Surgery
- [ ] 158 · Divergent Change
- [ ] 159 · Data Clumps
- [ ] 160 · Middle Man
- [ ] 161 · Inheritance Abuse
- [ ] 162 · Глобальное изменяемое состояние
- [ ] 163 · Скрытые зависимости
- [ ] 164 · Злоупотребление событиями
- [ ] 165 · Cargo Cult Programming

**Практика.** Провести ревью цепочки вызовов от контроллера до хранилища. Удалить лишнего посредника и подтвердить тестами сохранение результата и побочных эффектов.

## XII. Рефакторинг к паттернам

- [ ] 166 · Признаки необходимости паттерна
- [ ] 167 · От условий к Strategy
- [ ] 168 · От условий к State
- [ ] 169 · Выделение Factory
- [ ] 170 · Замена наследования делегированием
- [ ] 171 · Выделение Decorator
- [ ] 172 · От бизнес-условий к Specification
- [ ] 173 · Выделение Composite
- [ ] 174 · От прямых зависимостей к Observer
- [ ] 175 · Выделение Adapter и Facade
- [ ] 176 · Обратный рефакторинг и удаление паттернов
- [ ] 177 · Сохранение поведения при рефакторинге
- [ ] 178 · Оценка тестируемости и сопровождаемости

**Практика.** Зафиксировать поведение тестами. Ввести паттерн, затем убрать его и сравнить объём правок для одного и того же нового требования.

## XIII. Итоговый практический проект

- [ ] 179 · Система расчёта партнёрских комиссий и формирования инвойсов

**Практика.** Развивать монолит от одного тарифа до составных правил, корректировок, состояний счёта, интеграций и аудита. На обезличенных данных проверить итоговые суммы, повторный запуск и воспроизводимость расчёта после смены тарифов. Завершить ревью с обоснованием сохранённых и удалённых абстракций.

**Литература**

- Craig Larman — *Applying UML and Patterns*.
- Erich Gamma, Richard Helm, Ralph Johnson, John Vlissides — *Design Patterns: Elements of Reusable Object-Oriented Software*.
- Martin Fowler — *Patterns of Enterprise Application Architecture*, *Refactoring*.
- Joshua Kerievsky — *Refactoring to Patterns*.
- Eric Freeman, Elisabeth Robson — *Head First Design Patterns*.
- Mark Seemann, Steven van Deursen — *Dependency Injection Principles, Practices, and Patterns*.
- Frank Buschmann и соавторы — *Pattern-Oriented Software Architecture, Volume 1*.
- Eric Evans — *Domain-Driven Design*.
- John Ousterhout — *A Philosophy of Software Design*.
