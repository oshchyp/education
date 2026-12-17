[Все книги](../../README.md) · [Прогресс](../../PROGRESS.md)

# DevOps Engineering. CI/CD, инфраструктура, Observability и эксплуатация распределённых систем

Как довести изменение от коммита до production, убедиться, что пользователи получили проверенную версию, и восстановить обслуживание при сбое?

Утверждены 28 разделов и сквозной проект. Предварительная разбивка на главы (267) уточняется по мере обучения. Галочки отмечают опубликованные главы.

Начинаем после [Linux](../linux/README.md), [сетей](../networks/README.md), Git и [Docker](../docker/README.md). Основные эксперименты проводим локально на синтетических данных. Для каждой технологии разбираем исходную проблему, механизм, ограничения и цену эксплуатации.

**Разделы**

- [I. Основы DevOps](#i-основы-devops)
- [II. Устройство CI/CD](#ii-устройство-cicd)
- [III. Continuous Integration](#iii-continuous-integration)
- [IV. Инструменты CI/CD](#iv-инструменты-cicd)
- [V. Сборки и релизы](#v-сборки-и-релизы)
- [VI. Доставка и развёртывание](#vi-доставка-и-развёртывание)
- [VII. Миграции данных при релизах](#vii-миграции-данных-при-релизах)
- [VIII. Автоматизация администрирования](#viii-автоматизация-администрирования)
- [IX. Configuration Management и Ansible](#ix-configuration-management-и-ansible)
- [X. Infrastructure as Code](#x-infrastructure-as-code)
- [XI. Облачная инфраструктура](#xi-облачная-инфраструктура)
- [XII. Reverse Proxy и балансировка](#xii-reverse-proxy-и-балансировка)
- [XIII. Основы Observability](#xiii-основы-observability)
- [XIV. Prometheus и метрики](#xiv-prometheus-и-метрики)
- [XV. Grafana](#xv-grafana)
- [XVI. Централизованное логирование](#xvi-централизованное-логирование)
- [XVII. Distributed Tracing и APM](#xvii-distributed-tracing-и-apm)
- [XVIII. Оповещения и инциденты](#xviii-оповещения-и-инциденты)
- [XIX. Site Reliability Engineering](#xix-site-reliability-engineering)
- [XX. Высокая доступность и отказоустойчивость](#xx-высокая-доступность-и-отказоустойчивость)
- [XXI. Backup и Disaster Recovery](#xxi-backup-и-disaster-recovery)
- [XXII. Производительность и масштабирование](#xxii-производительность-и-масштабирование)
- [XXIII. Kubernetes](#xxiii-kubernetes)
- [XXIV. GitOps](#xxiv-gitops)
- [XXV. DevSecOps](#xxv-devsecops)
- [XXVI. Platform Engineering](#xxvi-platform-engineering)
- [XXVII. FinOps](#xxvii-finops)
- [XXVIII. Финальный проект](#xxviii-финальный-проект)

## I. Основы DevOps

- [ ] 001 · История DevOps и конфликт Development и Operations
- [ ] 002 · SDLC и путь изменения от коммита до пользователя
- [ ] 003 · Continuous Integration, Delivery и Deployment
- [ ] 004 · Infrastructure as Code, Immutable Infrastructure и Everything as Code
- [ ] 005 · Twelve-Factor App и конфигурация сервисов
- [ ] 006 · DevOps, SRE, Platform Engineering и DevSecOps
- [ ] 007 · DORA Metrics и обратная связь

**Практика.** Построить карту ручного релиза и определить, по каким событиям измерять задержки и частоту неудачных изменений.

## II. Устройство CI/CD

- [ ] 008 · Архитектура контроллера и исполнителей
- [ ] 009 · Webhooks, события и повторная доставка
- [ ] 010 · Pipeline, Stage, Job и Step
- [ ] 011 · Очереди, DAG и параллельное выполнение
- [ ] 012 · Hosted и Self-hosted Runners, Agents и Executors
- [ ] 013 · Изоляция заданий, переменные и Secrets
- [ ] 014 · Artifacts и Cache
- [ ] 015 · Распределённые запуски, блокировки и отмена
- [ ] 016 · Собственная CI-система на Go

**Практика.** Принять webhook, поставить сборку в очередь и сохранить артефакт из изолированной среды. Повтор события не должен запускать второй релиз.

## III. Continuous Integration

- [ ] 017 · Trunk-Based Development и Feature Branch Workflow
- [ ] 018 · Проверки Pull Request и правила слияния
- [ ] 019 · Зависимости, lock-файлы и воспроизводимость
- [ ] 020 · PHPStan, Code Style и Quality Gates
- [ ] 021 · Unit, Integration и Functional Tests с PHPUnit
- [ ] 022 · Тестовые PostgreSQL, Redis и Kafka
- [ ] 023 · Code Coverage и ограничения метрик
- [ ] 024 · Параллелизация, кеш и критический путь
- [ ] 025 · Monorepo и выбор затронутых компонентов
- [ ] 026 · Диагностика Flaky Tests

**Практика.** Собрать Symfony в Docker. Сломанный тест блокирует выпуск, а параллельные тесты не мешают друг другу.

## IV. Инструменты CI/CD

- [ ] 027 · GitHub Actions — события, workflows и матрицы
- [ ] 028 · GitHub Actions — переиспользование, runners и environments
- [ ] 029 · GitLab CI/CD — rules, needs и includes
- [ ] 030 · GitLab Runner и дочерние pipelines
- [ ] 031 · Jenkins — controller, agents и Jenkinsfile
- [ ] 032 · Jenkins — Shared Libraries и эксплуатация плагинов
- [ ] 033 · Обзор Bitbucket Pipelines и CircleCI

**Практика.** Перенести одну сборку между GitHub Actions, GitLab CI и Jenkins. Сравнить время, права исполнителей и поведение при сбое.

## V. Сборки и релизы

- [ ] 034 · Build Once, Deploy Many
- [ ] 035 · Semantic Versioning, Git Tags и Releases
- [ ] 036 · Docker tags и Image Digest
- [ ] 037 · Container Registry, GHCR и Harbor
- [ ] 038 · Репозитории зависимостей Nexus и Artifactory
- [ ] 039 · SBOM, подписи и происхождение артефактов
- [ ] 040 · Хранение, очистка и доступность версий для отката

**Практика.** Продвинуть образ из staging в production и подтвердить совпадение digest. Сохранить предыдущий образ для отката.

## VI. Доставка и развёртывание

- [ ] 041 · Различия development, testing, staging и production
- [ ] 042 · Автоматический деплой через SSH и Docker Compose
- [ ] 043 · Health Checks, Graceful Shutdown и Connection Draining
- [ ] 044 · Rolling Deployment и Zero Downtime
- [ ] 045 · Blue-Green Deployment
- [ ] 046 · Canary и Shadow Deployment
- [ ] 047 · Feature Flags и управление релизами
- [ ] 048 · Ручные подтверждения и критерии выпуска
- [ ] 049 · Rollback, Roll Forward и автоматический откат

**Практика.** Обновить Symfony и RoadRunner под непрерывной нагрузкой. Проверить завершение активных запросов и откат при провале health check.

## VII. Миграции данных при релизах

- [ ] 050 · Doctrine Migrations и совместимость схем
- [ ] 051 · Expand and Contract
- [ ] 052 · Блокировки DDL и создание индексов в PostgreSQL
- [ ] 053 · Пакетный Backfill и возобновление после сбоя
- [ ] 054 · Rolling Deployment двух версий и откат кода
- [ ] 055 · Обновление фоновых обработчиков
- [ ] 056 · Совместимость сообщений Kafka и RabbitMQ
- [ ] 057 · Версионирование и инвалидация кеша

**Практика.** Изменить таблицу на 10 млн строк под нагрузкой. Измерить ожидание блокировок и проверить обе версии приложения до удаления старого поля.

## VIII. Автоматизация администрирования

- [ ] 058 · Bash, Exit Codes и обработка ошибок
- [ ] 059 · Идемпотентность и повторный запуск
- [ ] 060 · SSH и удалённые команды
- [ ] 061 · Makefile и Taskfile
- [ ] 062 · Cron и systemd timers
- [ ] 063 · Python и Go для работы с инфраструктурными API

**Практика.** Прервать подготовку сервера на середине и повторить запуск. Сравнить итог с чистой установкой.

## IX. Configuration Management и Ansible

- [ ] 064 · История управления конфигурацией, Push и Pull
- [ ] 065 · Декларативные и императивные модели
- [ ] 066 · Ansible Inventory и подключение к группам серверов
- [ ] 067 · Playbooks, Tasks и Modules
- [ ] 068 · Variables, Facts и Jinja2
- [ ] 069 · Roles и Handlers
- [ ] 070 · Ansible Vault и проверка конфигураций
- [ ] 071 · Сравнение с Puppet, Chef и SaltStack

**Практика.** Подготовить чистую Ubuntu одной командой. При повторном запуске Ansible должен показать ноль изменений.

## X. Infrastructure as Code

- [ ] 072 · Terraform и OpenTofu — история и архитектура
- [ ] 073 · HCL, Providers, Resources и Data Sources
- [ ] 074 · Variables, Outputs и Modules
- [ ] 075 · Граф зависимостей, Plan и Apply
- [ ] 076 · Remote State и блокировки
- [ ] 077 · Drift Detection и Lifecycle
- [ ] 078 · Импорт существующей инфраструктуры
- [ ] 079 · Окружения и Terraform в CI/CD
- [ ] 080 · Границы Terraform и Ansible, альтернативы на Pulumi

**Практика.** Воспроизвести стенд из кода, изменить ресурс вручную и обнаружить расхождение в плане.

## XI. Облачная инфраструктура

- [ ] 081 · Виртуализация, IaaS, PaaS, SaaS и FaaS
- [ ] 082 · AWS Regions, Availability Zones и Shared Responsibility
- [ ] 083 · IAM и роли сервисов
- [ ] 084 · VPC, подсети и таблицы маршрутизации
- [ ] 085 · Internet Gateway, NAT Gateway и Security Groups
- [ ] 086 · EC2 и EBS
- [ ] 087 · S3 и жизненный цикл объектов
- [ ] 088 · RDS и ElastiCache
- [ ] 089 · Load Balancers и Auto Scaling
- [ ] 090 · Route 53 и CloudFront
- [ ] 091 · Lambda и управляемые сервисы
- [ ] 092 · Сопоставление AWS, Azure, Google Cloud, VPS и выделенных серверов

**Практика.** Спроектировать две зоны доступности, проследить маршрут трафика и оценить расходы до создания платных ресурсов.

## XII. Reverse Proxy и балансировка

- [ ] 093 · Forward Proxy, Reverse Proxy и уровни L4 и L7
- [ ] 094 · Nginx — Master, Workers и событийная модель
- [ ] 095 · Конфигурация, upstream, FastCGI и HTTP Proxy
- [ ] 096 · WebSocket, буферизация, Keep-Alive и пулы соединений
- [ ] 097 · Rate Limiting и кеширование
- [ ] 098 · TLS Termination, ACME и обновление сертификатов Let's Encrypt
- [ ] 099 · Round Robin, Least Connections и веса
- [ ] 100 · Consistent Hashing и Sticky Sessions
- [ ] 101 · HAProxy, Traefik и Envoy
- [ ] 102 · CDN и Cloudflare
- [ ] 103 · Собственный балансировщик на Go

**Практика.** Сравнить распределение запросов при разной скорости двух backend-серверов и проверить отключение недоступного узла.

## XIII. Основы Observability

- [ ] 104 · История мониторинга и границы наблюдаемости
- [ ] 105 · Black-box и White-box Monitoring
- [ ] 106 · Metrics, Logs, Traces и Profiling
- [ ] 107 · Instrumentation, Correlation ID и Trace ID
- [ ] 108 · Four Golden Signals, RED и USE
- [ ] 109 · Push и Pull
- [ ] 110 · Cardinality, Sampling, Retention и стоимость

**Практика.** Для медленного API сформулировать гипотезы и подобрать сигналы, позволяющие отличить насыщение CPU от ожидания базы.

## XIV. Prometheus и метрики

- [ ] 111 · Временные ряды и архитектура Prometheus
- [ ] 112 · Scraping, Targets и Service Discovery
- [ ] 113 · Labels и взрыв кардинальности
- [ ] 114 · Counter, Gauge, Histogram и Summary
- [ ] 115 · PromQL, rate и increase
- [ ] 116 · Распределения, среднее, p50, p95 и p99
- [ ] 117 · Recording Rules и Alerting Rules
- [ ] 118 · TSDB, WAL и сжатие
- [ ] 119 · Remote Write и высокая доступность
- [ ] 120 · VictoriaMetrics, Mimir и Thanos
- [ ] 121 · Linux и Docker — CPU, RAM, диски и сеть
- [ ] 122 · Nginx, PHP-FPM и RoadRunner
- [ ] 123 · PostgreSQL, Redis, Kafka и очереди
- [ ] 124 · Метрики Symfony и бизнес-операций
- [ ] 125 · Собственный Prometheus Exporter

**Практика.** Написать exporter и воспроизвести рост p99 при почти неизменном среднем. Проверить результат по исходной выборке.

## XV. Grafana

- [ ] 126 · Архитектура и Data Sources
- [ ] 127 · Dashboards, Panels и Variables
- [ ] 128 · Transformations и визуализация временных рядов
- [ ] 129 · Heatmaps и Annotations релизов
- [ ] 130 · Explore и переход от метрик к логам и трассам
- [ ] 131 · Alerting и Notification Policies
- [ ] 132 · Права, Provisioning и Dashboards as Code
- [ ] 133 · Проектирование дашбордов и антипаттерны

**Практика.** Восстановить из Git дашборды инфраструктуры, приложения, БД и бизнеса. Найти релиз, после которого выросла задержка.

## XVI. Централизованное логирование

- [ ] 134 · От Syslog до journald, stdout, stderr и logrotate
- [ ] 135 · Уровни, JSON, PSR-3 и Monolog
- [ ] 136 · Контекст запроса, Correlation ID и Audit Logs
- [ ] 137 · Маскирование секретов и персональных данных
- [ ] 138 · Сбор, буферы, Backpressure, потери и дубли
- [ ] 139 · Grafana Alloy и доставка в Loki
- [ ] 140 · Хранение Loki, labels и LogQL
- [ ] 141 · ELK — Logstash, Elasticsearch и Kibana
- [ ] 142 · OpenSearch и полнотекстовый поиск
- [ ] 143 · Индексация и стоимость Loki и Elasticsearch
- [ ] 144 · Fluent Bit, Vector и Graylog
- [ ] 145 · Retention и архивирование

**Практика.** Доставить одинаковые обезличенные логи в Loki и OpenSearch. Сравнить поиск по ID, объём хранения и потери при остановке приёмника.

## XVII. Distributed Tracing и APM

- [ ] 146 · Трассы, spans и критический путь
- [ ] 147 · Context Propagation и W3C Trace Context
- [ ] 148 · OpenTelemetry SDK и Collector
- [ ] 149 · Ручная и автоматическая инструментация
- [ ] 150 · Sampling и асинхронные границы Kafka
- [ ] 151 · Tempo и Jaeger
- [ ] 152 · Sentry и анализ исключений
- [ ] 153 · Continuous Profiling и Pyroscope
- [ ] 154 · Медленные SQL-запросы, N+1 и межсервисные задержки

**Практика.** Проследить запрос через Nginx, Node.js Gateway, Symfony, PostgreSQL, Redis, Kafka и Go Consumer до внешнего API. Локализовать добавленные 800 мс.

## XVIII. Оповещения и инциденты

- [ ] 155 · Alertmanager и Grafana Alerting
- [ ] 156 · Пороги и обнаружение аномалий
- [ ] 157 · Alert Fatigue, группировка и дедупликация
- [ ] 158 · Silences и Inhibition
- [ ] 159 · On-call, приоритеты и эскалация
- [ ] 160 · Incident Response, Runbooks и Playbooks
- [ ] 161 · Root Cause Analysis и Five Whys
- [ ] 162 · Blameless Postmortem, MTTA и MTTR

**Практика.** Вызвать каскад ошибок на стенде. Проверить маршрутизацию оповещения, восстановить сервис по инструкции и составить хронологию.

## XIX. Site Reliability Engineering

- [ ] 163 · История Google SRE и Toil
- [ ] 164 · Availability, Reliability и Fault Tolerance
- [ ] 165 · SLI, SLO и SLA
- [ ] 166 · Error Budget по времени и запросам
- [ ] 167 · Burn Rate и Multi-window Alerts
- [ ] 168 · Capacity Planning и риск релиза
- [ ] 169 · Цена дополнительной девятки доступности

**Практика.** Рассчитать бюджет ошибок на 30 дней для 99,9% и 99,99%. По скорости расходования бюджета принять решение о выпуске.

## XX. Высокая доступность и отказоустойчивость

- [ ] 170 · Single Point of Failure и резервирование
- [ ] 171 · Active-Active, Active-Passive, Heartbeat и Failover
- [ ] 172 · Quorum, Split Brain и Leader Election
- [ ] 173 · Принципы Raft
- [ ] 174 · CAP и модели согласованности
- [ ] 175 · Stateless и Stateful Services
- [ ] 176 · Репликация PostgreSQL и Patroni
- [ ] 177 · Redis Sentinel и Redis Cluster
- [ ] 178 · Отказоустойчивость брокеров сообщений
- [ ] 179 · Multi-AZ и Multi-Region
- [ ] 180 · Timeout, Retry и Exponential Backoff
- [ ] 181 · Circuit Breaker, Bulkhead и Graceful Degradation
- [ ] 182 · Chaos Engineering

**Практика.** Отключить основной узел учебного кластера, замерить время переключения и проверить сохранность подтверждённых записей.

## XXI. Backup и Disaster Recovery

- [ ] 183 · Full, Incremental и Differential Backup
- [ ] 184 · Snapshots, логические и физические копии
- [ ] 185 · PostgreSQL WAL Archiving и Point-in-Time Recovery
- [ ] 186 · pgBackRest и Restic
- [ ] 187 · Правило 3-2-1, шифрование и географическое разделение
- [ ] 188 · RPO, RTO и план аварийного восстановления
- [ ] 189 · Автоматическая проверка восстановления

**Практика.** Восстановить копию учебной БД на секунду до ошибочного удаления. Сверить контрольные записи и измерить фактические потери и время восстановления.

## XXII. Производительность и масштабирование

- [ ] 190 · Вертикальное и горизонтальное масштабирование
- [ ] 191 · Throughput, Latency, Concurrency и Saturation
- [ ] 192 · Теория очередей и закон Литтла
- [ ] 193 · Закон Амдала и пределы параллелизма
- [ ] 194 · Узкие места, Worker Pools и Connection Pools
- [ ] 195 · Backpressure и Load Shedding
- [ ] 196 · Capacity Planning и Autoscaling
- [ ] 197 · Load, Stress, Spike и Soak Tests
- [ ] 198 · k6, JMeter и Locust

**Практика.** Для 1000 запросов в секунду и среднего времени 200 мс рассчитать среднее число запросов в системе. Проверить оценку под нагрузкой и найти первое ограничение.

## XXIII. Kubernetes

- [ ] 199 · История оркестрации и границы применимости Kubernetes
- [ ] 200 · Control Plane, API Server и etcd
- [ ] 201 · Scheduler, Controller Manager и Reconciliation Loop
- [ ] 202 · Kubelet и Container Runtime
- [ ] 203 · Pod, ReplicaSet и Deployment
- [ ] 204 · StatefulSet и DaemonSet
- [ ] 205 · Job и CronJob
- [ ] 206 · Namespace, ConfigMap и Secret
- [ ] 207 · Resource Requests, Limits и вытеснение
- [ ] 208 · Liveness, Readiness и Startup Probes
- [ ] 209 · Сети Pod и CNI
- [ ] 210 · Service, ClusterIP, NodePort и LoadBalancer
- [ ] 211 · CoreDNS и обнаружение сервисов
- [ ] 212 · Ingress и Gateway API
- [ ] 213 · Network Policies
- [ ] 214 · Persistent Volumes, Storage Classes и CSI
- [ ] 215 · RBAC и Service Accounts
- [ ] 216 · HPA, VPA и Cluster Autoscaler
- [ ] 217 · Affinity, Anti-Affinity, Taints и Tolerations
- [ ] 218 · Pod Disruption Budget
- [ ] 219 · Helm и Kustomize
- [ ] 220 · Operators и Custom Resource Definitions
- [ ] 221 · Мониторинг и диагностика кластера
- [ ] 222 · Обновление кластера, Managed Kubernetes и стоимость

**Практика.** Перенести проект с Compose в локальный кластер, удалить Pod под нагрузкой и проследить восстановление. Сопоставить затраты с прежней схемой.

## XXIV. GitOps

- [ ] 223 · История GitOps и Git как источник желаемого состояния
- [ ] 224 · Push, Pull, Reconciliation и Configuration Drift
- [ ] 225 · Argo CD — архитектура и синхронизация
- [ ] 226 · Argo CD — приложения и окружения
- [ ] 227 · Концепции Flux CD
- [ ] 228 · Секреты в GitOps
- [ ] 229 · Progressive Delivery и Argo Rollouts
- [ ] 230 · Автоматический откат по метрикам

**Практика.** Выпустить версию через Git, проверить коррекцию ручного изменения и остановить Canary при росте ошибок.

## XXV. DevSecOps

- [ ] 231 · Least Privilege, Defense in Depth и Zero Trust
- [ ] 232 · IAM и RBAC в цепочке поставки
- [ ] 233 · HashiCorp Vault и ротация секретов
- [ ] 234 · Управление сертификатами
- [ ] 235 · SAST, DAST и Software Composition Analysis
- [ ] 236 · Trivy, проверка зависимостей и образов
- [ ] 237 · Secret Scanning и защита логов
- [ ] 238 · Supply Chain Security, SBOM, Cosign и SLSA
- [ ] 239 · Изоляция Runner и OIDC в CI/CD
- [ ] 240 · Hardening серверов и контейнеров
- [ ] 241 · Policy as Code и аудит

**Практика.** Проверить, что стенд отклоняет неподписанный образ, а задание сборки не получает права на production.

## XXVI. Platform Engineering

- [ ] 242 · Internal Developer Platform и Developer Experience
- [ ] 243 · Self-Service Infrastructure и Golden Paths
- [ ] 244 · Service Catalog и Backstage
- [ ] 245 · Инфраструктурные шаблоны и Reusable Pipelines
- [ ] 246 · Ephemeral и Preview Environments
- [ ] 247 · Стандарты микросервисов и границы команд
- [ ] 248 · Platform as a Product

**Практика.** Создать сервис из шаблона. Для Pull Request автоматически поднять временное окружение и проверить удаление ресурсов после закрытия.

## XXVII. FinOps

- [ ] 249 · Стоимость CPU, RAM, хранилищ и Network Egress
- [ ] 250 · Overprovisioning и Rightsizing
- [ ] 251 · Reserved и Spot Instances
- [ ] 252 · Стоимость телеметрии и сроки хранения
- [ ] 253 · Бюджеты и оповещения
- [ ] 254 · Стоимость запроса и обслуживания клиента
- [ ] 255 · Managed Services, Self-hosted и Total Cost of Ownership
- [ ] 256 · Экономика Kubernetes

**Практика.** Сравнить три варианта размещения при одинаковых нагрузке и SLO. Учесть время инженеров, резервирование и исходящий трафик.

## XXVIII. Финальный проект

- [ ] 257 · Ubuntu и ручной релиз
- [ ] 258 · Воспроизводимый стек Docker Compose
- [ ] 259 · GitHub Actions и автоматическая доставка
- [ ] 260 · Terraform и Ansible для окружений
- [ ] 261 · Метрики, логи, трассы и профили
- [ ] 262 · Несколько серверов и балансировка
- [ ] 263 · Отказоустойчивость и проверка восстановления
- [ ] 264 · Миграция в Kubernetes
- [ ] 265 · Управление релизами через GitOps
- [ ] 266 · Автомасштабирование и восстановление
- [ ] 267 · Практический экзамен по эксплуатации

**Практика.** На каждом этапе фиксировать исходную проблему, изменение, метрики до и после, цену решения и порядок отката. В финале воспроизвести стенд из Git и пройти экзамен.

### Архитектура учебного стенда

Cloudflare и балансировщик направляют трафик в Nginx. Он отдаёт frontend и проксирует API в Node.js Gateway. Symfony на RoadRunner работает с PostgreSQL и Redis, публикует события в Kafka. Go-воркеры обрабатывают события, записывают результаты в PostgreSQL и S3 и вызывают тестовый внешний API.

Для балансировки используем HAProxy, для доставки — GitHub Actions и Argo CD, для секретов — Vault. В Grafana связываем Prometheus, Loki, Tempo и Pyroscope через общие идентификаторы и метки релизов. Телеметрию собираем через OpenTelemetry и Alloy. Исключения исследуем в Sentry, уведомления направляем через Alertmanager. Нагрузку создаём в k6, восстановление проверяем с pgBackRest.

### Практический экзамен

На входе доступны симптомы и телеметрия. Причина заранее неизвестна. Для каждого случая нужно оценить влияние, проверить гипотезы, восстановить обслуживание, подтвердить результат измерениями и предложить профилактику.

- Сервер перестал отвечать.
- Загрузка CPU достигла 100%.
- Потребление памяти непрерывно растёт.
- PostgreSQL перестал принимать подключения.
- Время ответа API выросло до трёх секунд.
- Контейнер постоянно перезапускается.
- После релиза выросла доля HTTP 500.
- На диске закончилось место.
- Истёк TLS-сертификат.
- Растёт Kafka Consumer Lag.
- Потерян сервер базы данных.
- Удалены важные данные.
- Нагрузка выросла в десять раз.
- Счёт за облако вырос втрое.
