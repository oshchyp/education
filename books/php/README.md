[Все книги](../../README.md) · [Прогресс](../../PROGRESS.md)

# PHP. Внутреннее устройство, архитектура и эксплуатация

Как проследить путь запроса от Nginx до Zend Engine, объяснить расход ресурсов и проверить исправление под нагрузкой?

Утверждённая программа для опытных разработчиков. В каждой теме разбираем исходную проблему, теорию, архитектуру и реализацию, проводим эксперимент и формулируем выводы для production.

**Сквозной проект.** Отчёты по синтетическим кликам, лидам и комиссиям. Стенд постепенно расширяем в Docker Compose на Ubuntu. Используем Symfony, PostgreSQL, Redis, PHP CLI и Debug Build, Nginx, FPM, RoadRunner и FrankenPHP. Для отладки и измерений подключаем PhpStorm, Xdebug, KCacheGrind, Prometheus, Grafana и k6. Основную практику проводим бесплатными инструментами. Фиксируем версии, лимиты, входные данные и способ прогрева.

**Разделы**

- [I. Архитектура и внутреннее устройство PHP](#i-архитектура-и-внутреннее-устройство-php)
- [II. Управление памятью](#ii-управление-памятью)
- [III. Структуры данных и SPL](#iii-структуры-данных-и-spl)
- [IV. Объектная модель и механизмы языка](#iv-объектная-модель-и-механизмы-языка)
- [V. Модульная архитектура PHP](#v-модульная-архитектура-php)
- [VI. PHP и HTTP](#vi-php-и-http)
- [VII. CGI, FastCGI и PHP-FPM](#vii-cgi-fastcgi-и-php-fpm)
- [VIII. RoadRunner и долгоживущие приложения](#viii-roadrunner-и-долгоживущие-приложения)
- [IX. Стандартная библиотека и системное программирование](#ix-стандартная-библиотека-и-системное-программирование)
- [X. PDO и взаимодействие с базами данных](#x-pdo-и-взаимодействие-с-базами-данных)
- [XI. Отладка приложений](#xi-отладка-приложений)
- [XII. Профилирование и производительность](#xii-профилирование-и-производительность)
- [XIII. Диагностика проблем в Production](#xiii-диагностика-проблем-в-production)
- [XIV. Итоговый инженерный практикум](#xiv-итоговый-инженерный-практикум)

## I. Архитектура и внутреннее устройство PHP

- [ ] 001 · История и эволюция PHP  
  От CGI к Zend Engine, изменения PHP 5–8, Shared Nothing и долгоживущие приложения.
- [ ] 002 · Архитектура PHP  
  Zend Engine, Core, SAPI, стандартная библиотека, расширения, системные зависимости и сборка php-src.
- [ ] 003 · Жизненный цикл PHP  
  Запуск процесса, MINIT, RINIT, выполнение, RSHUTDOWN и MSHUTDOWN. Сравнение CLI, FPM и RoadRunner.
- [ ] 004 · Как PHP исполняет исходный код  
  Lexer, токены, Parser, AST, Opcodes, Zend VM, стек вызовов и Execution Frames.

**Практика.** Собрать PHP, изучить Opcodes арифметического выражения и сверить результат с собственным интерпретатором.

## II. Управление памятью

- [ ] 005 · Организация памяти процесса PHP  
  Stack, Heap, страницы, Zend Memory Manager, фрагментация, memory_limit, memory_get_usage и пиковое потребление. RSS, PSS, USS и VSZ.
- [ ] 006 · Внутреннее представление переменных  
  zval, строки, массивы, объекты, Interned Strings, Reference Counting, Copy-on-Write и ссылки.
- [ ] 007 · Garbage Collector  
  Циклы, Root Buffer, деструкторы, gc_status, gc_collect_cycles, gc_mem_caches, WeakReference и WeakMap.

**Практика.** Измерить память до и после изменения копии массива, повторить со ссылкой. На циклическом графе проверить освобождение объектов через WeakReference.

## III. Структуры данных и SPL

- [ ] 008 · Внутреннее устройство массивов PHP  
  HashTable, Buckets, коллизии, Packed и Mixed Arrays, рост, удаление, foreach, сортировка, амортизированная сложность и CPU Cache. Сравнение с C и Go.
- [ ] 009 · Standard PHP Library  
  SplFixedArray, SplDoublyLinkedList, SplStack, SplQueue, SplHeap, SplMinHeap, SplMaxHeap, SplPriorityQueue, SplObjectStorage и ArrayObject.
- [ ] 010 · Альтернативные структуры данных  
  Vector, Deque, Map, Set и PriorityQueue из ext-ds, слабые ссылки, LRU Cache и кольцевой буфер.
- [ ] 011 · Итераторы и ленивые вычисления  
  Traversable, Iterator, IteratorAggregate, ArrayAccess, Countable, рекурсивные и составные итераторы, фильтрация, генераторы, yield и yield from.

**Практика.** Реализовать хеш-таблицу, стек, очередь, кучу и LRU. Сравнить операции и память с готовыми структурами. Ленивой коллекцией обработать многогигабайтный CSV в пределах 128 МиБ и сверить число строк.

## IV. Объектная модель и механизмы языка

- [ ] 012 · Внутреннее устройство объектов  
  zend_object, Object Handlers, таблицы методов и свойств, наследование, Late Static Binding, Traits, клонирование, анонимные классы, Enum, readonly и Lazy Objects.
- [ ] 013 · Система типов и представление данных  
  strict_types, Type Juggling, вариантность, переполнение, IEEE 754, денежные расчёты и Generics в статическом анализе.
- [ ] 014 · Замыкания, Reflection и метапрограммирование  
  Захват переменных, привязка $this, Callables, Attributes, Proxy Objects, генерация кода и стоимость Reflection.
- [ ] 015 · Ошибки и исключения  
  Throwable, Error, Exception, Stack Unwinding, обработчики, Shutdown Functions, Fatal Errors и исчерпание памяти.

**Практика.** Сверить расчёт комиссии с точным эталоном. Реализовать DI Container с Autowiring и Attributes, сравнить граф зависимостей с контейнером Symfony.

## V. Модульная архитектура PHP

- [ ] 016 · Расширения PHP  
  Статическая и динамическая сборка, .so, PHP и Zend Extensions, PECL, ABI, ZTS/NTS, FFI, регистрация функций и классов.
- [ ] 017 · Конфигурация PHP  
  Поиск php.ini, conf.d, .user.ini, ini_set, окружение Docker, приоритеты директив, лимиты и логирование в CLI и FPM.
- [ ] 018 · Автозагрузка классов и Composer  
  include, require, include_path, Realpath Cache, spl_autoload_register, PSR-0/4, ClassLoader, vendor/composer, Classmap, files, authoritative mode, APCu, OPcache, разрешение зависимостей и composer.lock.

**Практика.** Собрать расширение на C и проверить загрузку в двух SAPI. Реализовать PSR-4 с Classmap, сравнить найденные пути и число файловых операций с Composer.

## VI. PHP и HTTP

- [ ] 019 · SAPI и способы запуска PHP  
  CLI, встроенный сервер, CGI, FastCGI, PHP-CGI, FPM, mod_php и Embed SAPI.
- [ ] 020 · Путь HTTP-запроса  
  Nginx, TCP и Unix-сокеты, SCRIPT_FILENAME, DOCUMENT_ROOT, REQUEST_URI, тело запроса, Symfony Kernel, заголовки, Output Buffering и fastcgi_finish_request.
- [ ] 021 · Формирование суперглобальных переменных  
  $_GET, $_POST, $_FILES, $_SERVER, $_COOKIE, $_REQUEST, $_ENV, $_SESSION и $GLOBALS. php://input, JSON, формы, multipart, PUT/PATCH, повторяющиеся и вложенные ключи, variables_order, request_order, max_input_vars, post_max_size, upload_max_filesize и enable_post_data_reading.
- [ ] 022 · Сессии PHP  
  Session ID, Cookie, файловое хранилище и Redis, сериализация, блокировки, TTL, сборка мусора и session_write_close.

**Практика.** Написать парсер Query String и сравнить с PHP. Проследить формирование Symfony Request под FPM и RoadRunner. Реализовать Session Handler и измерить ожидание двух запросов с одной сессией.

## VII. CGI, FastCGI и PHP-FPM

- [ ] 023 · CGI и FastCGI  
  Стоимость запуска процесса, записи протокола, параметры, STDIN, STDOUT, STDERR, постоянные соединения и Process Manager.
- [ ] 024 · Архитектура PHP-FPM  
  Master, fork, Worker Pools, Listening Socket, очереди, изоляция, Shared Memory, сигналы, Graceful Reload и восстановление после сбоя.
- [ ] 025 · Конфигурация и оптимизация PHP-FPM  
  static, dynamic, ondemand, pm.max_children, pm.start_servers, pm.min_spare_servers, pm.max_spare_servers, pm.max_requests, pm.process_idle_timeout, listen.backlog, request_terminate_timeout, request_slowlog_timeout, slowlog и pm.status_path. Закон Литтла, очереди, лимиты Docker и PostgreSQL, 502 и 504.
- [ ] 026 · OPcache и JIT  
  Общая память, оптимизации Opcodes, Interned Strings, инвалидация, проверка времени изменения, Preloading, File Cache, CLI, деплой, Tracing и Function JIT.

**Практика.** Написать локальный FastCGI-клиент. При 200 запросах/с и среднем времени обслуживания 0,15 с оценить среднюю занятость в 30 воркеров. Проверить запас под пиками по очереди и P99. Сравнить OPcache и JIT на двух типах нагрузки.

## VIII. RoadRunner и долгоживущие приложения

- [ ] 027 · Архитектура RoadRunner  
  Go, Plugins, Worker Pool, PHP CLI, Goridge, IPC, PSR-7, Symfony, распределение запросов и Graceful Shutdown.
- [ ] 028 · Конфигурация RoadRunner  
  .rr.yaml, HTTP, размеры пула, ограничения заданий и памяти, TTL, таймауты, Supervisor, RPC, Health Checks, логи, метрики, Docker и деплой.
- [ ] 029 · Управление состоянием долгоживущих приложений  
  Singleton, static, Symfony DI, ResetInterface, Doctrine EntityManager, Identity Map, Unit of Work, транзакции, Redis, логи, кеши и глобальные настройки.
- [ ] 030 · Альтернативные серверные архитектуры  
  FrankenPHP, Swoole, OpenSwoole, ReactPHP, Amp, Workerman и Laravel Octane. Воркеры, события и корутины.

**Практика.** Воспроизвести перенос контекста между двумя учебными пользователями в одном воркере. После исправления проверить изоляцию при том же PID.

## IX. Стандартная библиотека и системное программирование

- [ ] 031 · PHP Streams  
  Resources, Wrappers, Context, Filters, буферизация, блокировки, php://memory, temp, input, output и стандартные потоки.
- [ ] 032 · Файловая система  
  Дескрипторы, inode, системные вызовы, SPL, обход каталогов, ссылки, блокировки, гонки, атомарная запись, временные файлы, Stat и Realpath Cache.
- [ ] 033 · Процессы и межпроцессное взаимодействие  
  pcntl, posix, fork, exec, proc_open, сигналы, зомби, демоны, Pipes, Unix-сокеты, разделяемая память, семафоры, очереди и ограничения многопоточности.
- [ ] 034 · Сетевое программирование  
  TCP, UDP, Socket API, stream_select, таймауты, DNS, TLS, libcurl, повторное использование соединений и curl_multi.
- [ ] 035 · Асинхронность и конкурентность  
  Event Loop, select, poll, epoll, генераторы, Fibers, корутины, Promises, Futures, Backpressure, отмена задач, Amp, ReactPHP, Node.js и Go.
- [ ] 036 · Другие полезные подсистемы PHP  
  DateTime и DST, Intl, Mbstring, PCRE и backtracking, JSON, serialize, BCMath, GMP, Random, Hash, Sodium, XMLReader, DOM, Phar, Tokenizer, APCu и Zlib.

**Практика.** Создать Stream Filter и сверить контрольную сумму результата. Написать пул процессов, локальный HTTP-сервер и Event Loop на Fibers. Проверить, что медленный клиент не задерживает быстрый.

## X. PDO и взаимодействие с базами данных

- [ ] 037 · Архитектура PDO  
  Драйверы PostgreSQL и MySQL, клиентские библиотеки, DSN, PDOStatement, Fetch Modes, преобразование типов, ошибки и транзакции.
- [ ] 038 · Prepared Statements  
  Нативная подготовка и эмуляция, параметры, bindParam и bindValue, повторное исполнение и планировщик СУБД.
- [ ] 039 · Управление соединениями с БД  
  Persistent Connections, пулы, PgBouncer, состояние сессии, разрывы, таймауты, лимиты, буферизация и потоковое чтение. Границы PDO, Doctrine DBAL и ORM.

**Практика.** Написать слой доступа к данным поверх PDO. Сравнить идентификаторы серверных сессий под FPM и RoadRunner, проверить откат транзакции при исключении.

## XI. Отладка приложений

- [ ] 040 · Принципы работы отладчиков  
  Zend VM, DBGp, Call Stack, Stack Frames, Step Into/Over/Out, условные остановки, Watch, вычисление выражений, исключения и влияние на время исполнения.
- [ ] 041 · Xdebug и PhpStorm  
  Установка в Ubuntu и Docker, режимы Xdebug, client_host, client_port, IDE Key, Path Mapping, HTTP, CLI, PHPUnit, Messenger, FPM, RoadRunner и дочерние процессы.
- [ ] 042 · Продвинутые техники отладки  
  Остановки по аргументу и итерации, изменение объекта, исключения в зависимостях, Function Trace, рекурсия и нерегулярные ошибки.

**Практика.** Остановиться в нужной итерации расчёта инвойса. Проследить запрос от public/index.php до Doctrine DBAL и указать место появления неверного SQL-параметра.

## XII. Профилирование и производительность

- [ ] 043 · Как работают профилировщики  
  Instrumentation, Sampling, Tracing, CPU и Wall Time, Inclusive и Exclusive Time, Call Graph, Call Tree, Flame Graph, аллокации, удерживаемая память и погрешность.
- [ ] 044 · Инструменты профилирования PHP  
  Xdebug Profiler, KCacheGrind, PhpStorm, Blackfire, XHProf, Excimer, Symfony Profiler, PHPBench и php-spx. Совместимость и стоимость инструментов.
- [ ] 045 · Методология измерения производительности  
  Микротесты, Throughput, Latency, среднее, медиана, дисперсия, стандартное отклонение, P50/P95/P99, прогрев CPU Cache и OPcache, закон Амдала.
- [ ] 046 · Нагрузочное тестирование  
  ApacheBench, wrk, k6, модели нагрузки, Stress, Spike и Soak Testing, насыщение, очереди и деградация.

**Практика.** Для вызова в 1000 мс с непересекающимися дочерними вызовами 800 и 150 мс проверить собственные 50 мс. Профилировать медленный endpoint, затем повторить замеры без профилировщика до и после исправления.

## XIII. Диагностика проблем в Production

- [ ] 047 · Поиск утечек памяти  
  Циклы, живые ссылки, static, кеши, замыкания, слушатели, логи, Doctrine, ресурсы, фрагментация и нативные аллокации. memory_get_usage, gc_status, WeakReference, debug_zval_dump, php-meminfo, Xdebug и Valgrind.
- [ ] 048 · Диагностика высокой загрузки CPU  
  Циклы, алгоритмы, сериализация, PCRE, GC, переключения контекста, User/System Time, throttling, perf и Flame Graph.
- [ ] 049 · Диагностика медленных и зависших запросов  
  Блокирующий I/O, SQL, сессии, HTTP, DNS, очереди, пулы, FPM Slowlog, системные вызовы, таймауты, 502 и 504.
- [ ] 050 · Системная диагностика PHP в Linux  
  ps, top, htop, strace, lsof, ss, pmap, smem, pidstat, perf, gdb, Valgrind, /proc и dmesg. Segfault, Core Dump, OOM Killer, OOMKilled, дескрипторы и зомби.
- [ ] 051 · Мониторинг и наблюдаемость  
  Структурированные логи, Request ID, Correlation ID, OpenTelemetry, Distributed Tracing, Prometheus, Grafana, Elastic APM, метрики FPM, RoadRunner, GC и задержек.

**Практика.** После прогрева одного воркера записывать PID, память PHP, RSS и число живых объектов каждые 1000 запросов. Найти удерживающую ссылку и повторить нагрузку без перезапуска. Проверить прекращение накопления объектов. Отдельно воспроизвести 100% загрузки ядра и ожидание 10 секунд при низком CPU. Различить случаи по метрикам и трассировкам.

## XIV. Итоговый инженерный практикум

- [ ] 052 · Создание собственного PHP Application Server  
  Master, пул, сигналы, HTTP, IPC, распределение задач, загрузка приложения, очистка состояния, контроль памяти, перезапуск, Graceful Shutdown, логи и метрики.
- [ ] 053 · Сравнительное исследование серверных архитектур  
  Nginx + FPM, RoadRunner, FrankenPHP и учебный сервер. Простой ответ, JSON, PostgreSQL, Doctrine, коллекции, внешний HTTP, вычисления и длительная нагрузка.
- [ ] 054 · Расследование производственного инцидента  
  После деплоя растут память и задержки, появляются 504, PostgreSQL исчерпывает соединения. Перезапуск временно снимает симптомы.

**Практика.** Сравнить CPU, память, RPS, задержки и стоимость запроса при одинаковых лимитах. Подготовить Postmortem с гипотезами, доказательствами, исправлением и повторным нагрузочным тестом.

**Первоисточники для работы над главами**

[PHP Manual](https://www.php.net/manual/en/) · [php-src](https://github.com/php/php-src) · [PHP RFC](https://wiki.php.net/rfc) · [PHP Internals Book](https://www.phpinternalsbook.com/) · [Composer](https://github.com/composer/composer) · [Xdebug](https://xdebug.org/docs/) · [RoadRunner](https://docs.roadrunner.dev/) · [Symfony](https://github.com/symfony/symfony) · [Linux man-pages](https://man7.org/linux/man-pages/)
