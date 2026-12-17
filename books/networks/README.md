[Все книги](../../README.md) · [Прогресс](../../PROGRESS.md)

# Компьютерные сети и устройство интернета

Что происходит от ввода `https://example.com` в браузере до получения ответа? Проследим запрос от сетевого интерфейса до backend-приложения и научимся находить причину сбоя по пакетам, системным вызовам и журналам.

Утверждённая программа включает 182 главы и финальный проект. Лаборатория — Ubuntu Linux. Примеры пишем на Go, PHP и при необходимости C.

**Разделы**

- [I. Основы компьютерных сетей](#i-основы-компьютерных-сетей)
- [II. Физический и канальный уровни](#ii-физический-и-канальный-уровни)
- [III. IP-адресация и подсети](#iii-ip-адресация-и-подсети)
- [IV. Маршрутизация и глобальный интернет](#iv-маршрутизация-и-глобальный-интернет)
- [V. Транспортный уровень](#v-транспортный-уровень)
- [VI. Сетевой стек Linux и сокеты](#vi-сетевой-стек-linux-и-сокеты)
- [VII. DNS](#vii-dns)
- [VIII. HTTP](#viii-http)
- [IX. HTTPS и TLS](#ix-https-и-tls)
- [X. Прокси и балансировка нагрузки](#x-прокси-и-балансировка-нагрузки)
- [XI. VPN и туннелирование](#xi-vpn-и-туннелирование)
- [XII. Сетевая инфраструктура Linux](#xii-сетевая-инфраструктура-linux)
- [XIII. Протоколы взаимодействия приложений](#xiii-протоколы-взаимодействия-приложений)
- [XIV. Сетевая безопасность](#xiv-сетевая-безопасность)
- [XV. Производительность и диагностика](#xv-производительность-и-диагностика)
- [XVI. Финальный проект](#xvi-финальный-проект)

## I. Основы компьютерных сетей

- [ ] 001 · История сетей, ARPANET и рождение интернета
- [ ] 002 · Как компьютеры передают информацию
- [ ] 003 · Коммутация каналов и пакетов
- [ ] 004 · Зачем нужны протоколы
- [ ] 005 · Модели OSI и TCP/IP
- [ ] 006 · Инкапсуляция и декапсуляция
- [ ] 007 · Bandwidth, Throughput, Latency, RTT, Jitter и Packet Loss
- [ ] 008 · Hub, Switch, Router, Modem и Access Point

**Практика.** Нарисовать путь запроса и для каждого участка указать устройство, единицу передачи и источник задержки.

## II. Физический и канальный уровни

- [ ] 009 · Передача битов по меди, оптоволокну и радио
- [ ] 010 · Сетевая карта (NIC)
- [ ] 011 · Структура Ethernet Frame
- [ ] 012 · MAC-адреса
- [ ] 013 · Switch и MAC Address Table
- [ ] 014 · Unicast, Broadcast, Multicast и Anycast
- [ ] 015 · ARP и сопоставление IPv4 с MAC
- [ ] 016 · VLAN и разделение сетей
- [ ] 017 · Как работает Wi-Fi

**Практика.** Найти ARP-запрос и ответ в Wireshark, сверить адреса с ip neigh.

## III. IP-адресация и подсети

- [ ] 018 · IPv4 и структура пакета
- [ ] 019 · Двоичное представление IP-адресов
- [ ] 020 · Маски и побитовые операции
- [ ] 021 · CIDR и Subnetting
- [ ] 022 · Network Address, Broadcast и диапазоны хостов
- [ ] 023 · Публичные, приватные и специальные адреса
- [ ] 024 · Статическая адресация и DHCP
- [ ] 025 · Localhost, Loopback и 0.0.0.0
- [ ] 026 · Зачем появился IPv6 и как он устроен
- [ ] 027 · Neighbor Discovery, SLAAC и Dual Stack

**Практика.** Написать калькулятор подсетей. Для 192.168.10.147/26 проверить адрес сети .128, broadcast .191 и 62 адреса хостов.

## IV. Маршрутизация и глобальный интернет

- [ ] 028 · Как маршрутизатор выбирает путь
- [ ] 029 · Routing Table и Default Gateway
- [ ] 030 · Longest Prefix Match
- [ ] 031 · Статическая и динамическая маршрутизация
- [ ] 032 · ICMP, ping, TTL и traceroute
- [ ] 033 · MTU, MSS, фрагментация и Path MTU Discovery
- [ ] 034 · NAT, SNAT, DNAT и PAT
- [ ] 035 · Port Forwarding и CGNAT
- [ ] 036 · Провайдеры и магистральные сети
- [ ] 037 · Autonomous Systems, ASN и BGP
- [ ] 038 · Peering, Transit и Internet Exchange Points
- [ ] 039 · Путь пакета между континентами

**Практика.** Предсказать следующий узел по таблице маршрутов, проверить через ip route get и объяснить пропуски в traceroute.

## V. Транспортный уровень

- [ ] 040 · Задачи транспортного уровня
- [ ] 041 · Порты, сокеты и идентификация соединений
- [ ] 042 · UDP и структура датаграммы
- [ ] 043 · TCP и структура сегмента
- [ ] 044 · Three-Way Handshake
- [ ] 045 · Sequence Number и Acknowledgment Number
- [ ] 046 · Гарантии доставки и восстановление потерь
- [ ] 047 · Sliding Window и Flow Control
- [ ] 048 · Congestion Control, Slow Start, CUBIC и BBR
- [ ] 049 · Retransmission, RTT и расчёт таймаутов
- [ ] 050 · Завершение TCP-соединения
- [ ] 051 · TCP State Machine, TIME_WAIT и CLOSE_WAIT
- [ ] 052 · TCP Keepalive, Nagle и Delayed ACK
- [ ] 053 · Поток байтов и границы сообщений
- [ ] 054 · Head-of-Line Blocking
- [ ] 055 · Выбор между TCP и UDP

**Практика.** Сопоставить ACK с переданными байтами. Вычислить Bandwidth-Delay Product для 100 Мбит/с и RTT 100 мс (1,25 МБ), измерить влияние размера окна на скорость.

## VI. Сетевой стек Linux и сокеты

- [ ] 056 · Архитектура сетевого стека Linux
- [ ] 057 · Путь пакета от NIC до приложения
- [ ] 058 · Kernel Space и User Space
- [ ] 059 · Сокет как файловый дескриптор
- [ ] 060 · socket, bind, listen, accept и connect
- [ ] 061 · read, write, send и recv
- [ ] 062 · Socket Buffers и очереди соединений
- [ ] 063 · Blocking и Non-blocking I/O
- [ ] 064 · I/O Multiplexing, select, poll и epoll
- [ ] 065 · Event Loop и тысячи соединений
- [ ] 066 · Unix Domain Sockets
- [ ] 067 · Лимиты дескрипторов и Ephemeral Ports
- [ ] 068 · Zero-copy, sendfile и основы io_uring

**Практика.** Написать TCP-клиент, TCP- и UDP-серверы. Реализовать протокол с длиной сообщения и обслужить несколько клиентов. Проверить через strace обработку частичных чтений.

## VII. DNS

- [ ] 069 · История DNS и ограничения hosts
- [ ] 070 · Иерархия доменных имён
- [ ] 071 · Root, TLD и Authoritative Servers
- [ ] 072 · Recursive Resolver и итеративные запросы
- [ ] 073 · Записи A, AAAA, CNAME, MX, TXT, NS, PTR, SOA и SRV
- [ ] 074 · Зоны и делегирование
- [ ] 075 · DNS Cache, TTL и Negative Caching
- [ ] 076 · Формат DNS-сообщения
- [ ] 077 · DNS поверх UDP и TCP
- [ ] 078 · Linux, /etc/hosts, /etc/resolv.conf, NSS и systemd-resolved
- [ ] 079 · DNSSEC, DoH и DoT
- [ ] 080 · DNS Load Balancing и GeoDNS

**Практика.** Пройти цепочку делегирования и написать DNS-клиент. Сравнить разобранный бинарный ответ с dig для той же учебной зоны.

## VIII. HTTP

- [ ] 081 · История HTTP и Web
- [ ] 082 · URI, URL, URN и Percent Encoding
- [ ] 083 · Структура Request и Response
- [ ] 084 · Методы, безопасность и идемпотентность
- [ ] 085 · Семантика Status Codes
- [ ] 086 · HTTP Headers
- [ ] 087 · Content-Type, MIME и Content Negotiation
- [ ] 088 · Content-Length и Chunked Transfer Encoding
- [ ] 089 · Multipart, загрузка файлов и Streaming
- [ ] 090 · Cookies, Sessions и сохранение состояния
- [ ] 091 · HTTP Authentication
- [ ] 092 · Cache-Control, ETag и Last-Modified
- [ ] 093 · Gzip, Brotli и Zstandard
- [ ] 094 · Persistent Connections и Connection Pooling
- [ ] 095 · HTTP/1.0 и HTTP/1.1
- [ ] 096 · HTTP/2, Multiplexing и HPACK
- [ ] 097 · QUIC и HTTP/3
- [ ] 098 · Same-Origin Policy, CORS и Preflight

**Практика.** Написать учебный HTTP/1.1-сервер поверх TCP. Проверить два запроса в одном соединении. Сопоставить данные запроса с $_GET, $_POST, $_COOKIE и $_FILES в PHP.

## IX. HTTPS и TLS

- [ ] 099 · Задачи шифрования трафика
- [ ] 100 · Симметричное и асимметричное шифрование
- [ ] 101 · Хеширование, MAC и цифровые подписи
- [ ] 102 · Diffie–Hellman на числовом примере
- [ ] 103 · История SSL и TLS
- [ ] 104 · TLS Handshake и сеансовые ключи
- [ ] 105 · Сертификаты X.509
- [ ] 106 · PKI, Certificate Authorities и Chain of Trust
- [ ] 107 · Проверка сертификата браузером
- [ ] 108 · SNI и ALPN
- [ ] 109 · TLS 1.2 и TLS 1.3
- [ ] 110 · Session Resumption и 0-RTT
- [ ] 111 · mTLS
- [ ] 112 · Let's Encrypt, ACME и обновление сертификатов
- [ ] 113 · TLS Termination

**Практика.** Создать локальный CA и сертификат тестового сервера. Проверить через OpenSSL успешное соединение и отказ при неверном имени, найти этапы handshake в Wireshark.

## X. Прокси и балансировка нагрузки

- [ ] 114 · Forward Proxy и Reverse Proxy
- [ ] 115 · HTTP Proxy и CONNECT
- [ ] 116 · SOCKS4 и SOCKS5
- [ ] 117 · Transparent Proxy
- [ ] 118 · Устройство Nginx
- [ ] 119 · L4 и L7 Load Balancing
- [ ] 120 · Round Robin, Least Connections и Hashing
- [ ] 121 · Health Checks и Failover
- [ ] 122 · Sticky Sessions
- [ ] 123 · X-Forwarded-For, Forwarded, X-Real-IP и PROXY Protocol
- [ ] 124 · Trusted Proxies и реальный IP клиента
- [ ] 125 · API Gateway
- [ ] 126 · CDN, Edge Servers и Cloudflare
- [ ] 127 · Reverse Proxy Caching, Buffering и Timeouts

**Практика.** Проследить запрос через Nginx, Node.js API Gateway и RoadRunner до Symfony. Для каждого соединения указать адреса сторон, границы TLS и доверенные заголовки.

## XI. VPN и туннелирование

- [ ] 128 · Принцип туннелирования
- [ ] 129 · Инкапсуляция пакета в пакет
- [ ] 130 · TUN и TAP
- [ ] 131 · Как работает VPN
- [ ] 132 · Remote Access и Site-to-Site
- [ ] 133 · Full Tunnel и Split Tunnel
- [ ] 134 · WireGuard
- [ ] 135 · OpenVPN и IPsec
- [ ] 136 · SSH Tunneling
- [ ] 137 · VPN, Proxy и Tor
- [ ] 138 · DNS Leaks, IPv6 Leaks и границы приватности

**Практика.** Соединить два Linux-окружения через WireGuard. Сравнить маршруты и захваты пакетов на туннельном и внешнем интерфейсах.

## XII. Сетевая инфраструктура Linux

- [ ] 139 · Сетевые интерфейсы Linux
- [ ] 140 · Ubuntu, Netplan и NetworkManager
- [ ] 141 · Виртуальные интерфейсы и Linux Bridge
- [ ] 142 · Network Namespaces
- [ ] 143 · Virtual Ethernet Pair (veth)
- [ ] 144 · IP Forwarding между сетями
- [ ] 145 · Netfilter и жизненный цикл пакета
- [ ] 146 · iptables и nftables
- [ ] 147 · Stateful Firewall и Connection Tracking
- [ ] 148 · Реализация NAT в Linux
- [ ] 149 · Traffic Control, QoS и tc
- [ ] 150 · Сети контейнеров

**Практика.** Воспроизвести базовую сеть Docker вручную. Соединить два namespace через veth и bridge, проверить связь между ними и выход через NAT.

## XIII. Протоколы взаимодействия приложений

- [ ] 151 · WebSocket и HTTP Upgrade
- [ ] 152 · Server-Sent Events
- [ ] 153 · Short Polling и Long Polling
- [ ] 154 · gRPC, Protobuf и HTTP/2
- [ ] 155 · SSH и удалённый доступ
- [ ] 156 · FTP, FTPS, SFTP и SCP
- [ ] 157 · SMTP, IMAP и POP3
- [ ] 158 · NTP и синхронизация времени
- [ ] 159 · Основы AMQP и MQTT
- [ ] 160 · Обзор протоколов PostgreSQL и Redis

**Практика.** Доставить одно событие через polling, SSE и WebSocket. Сравнить число запросов и задержку при одинаковой частоте событий.

## XIV. Сетевая безопасность

- [ ] 161 · Модель сетевых угроз
- [ ] 162 · Sniffing, Spoofing и Man-in-the-Middle
- [ ] 163 · DoS, DDoS и защита
- [ ] 164 · Угрозы DNS и защитные механизмы
- [ ] 165 · Сегментация и DMZ
- [ ] 166 · Firewall, WAF, IDS и IPS
- [ ] 167 · Rate Limiting, Token Bucket и Leaky Bucket
- [ ] 168 · Zero Trust и доверие между сервисами
- [ ] 169 · Безопасная публикация backend-приложений

**Практика.** Составить матрицу разрешённых соединений стенда и проверить доступ из каждой зоны. Сравнить поведение двух алгоритмов ограничения нагрузки на коротком всплеске запросов.

## XV. Производительность и диагностика

- [ ] 170 · Диагностика по уровням сетевой модели
- [ ] 171 · Маршруты и доступность узлов
- [ ] 172 · TCP-соединения и состояния сокетов
- [ ] 173 · Захват и анализ пакетов
- [ ] 174 · Диагностика DNS
- [ ] 175 · Диагностика TLS и сертификатов
- [ ] 176 · Измерение этапов HTTP-запроса
- [ ] 177 · Connection Refused, Connection Reset, Broken Pipe и Timeout
- [ ] 178 · Причины 499, 502, 503 и 504
- [ ] 179 · Исчерпание портов, сокетов и дескрипторов
- [ ] 180 · Поиск узких мест и оптимизация
- [ ] 181 · Retry, Backoff, Jitter и Retry Storm
- [ ] 182 · Моделирование задержек и потерь

**Практика.** Внести задержку и потери через tc. Локализовать сбой по таймингам curl, журналам и захвату трафика. Сравнить измерения до сбоя, во время него и после восстановления.

## XVI. Финальный проект

Собрать в Linux несколько виртуальных сетей с маршрутизацией, NAT и firewall. Настроить локальный DNS, HTTPS reverse proxy и балансировку между двумя экземплярами API. Изолировать PostgreSQL и организовать административный доступ через WireGuard.

**Проверка проекта**

- По доменному имени клиент получает ответ через HTTPS от обоих экземпляров API по очереди.
- После отключения одного экземпляра балансировщик направляет новые запросы на исправный после проверки его состояния.
- PostgreSQL доступен приложению и администратору через VPN. Прямое внешнее подключение заблокировано.
- Для смоделированного сбоя предъявлены захват трафика, журналы и повторный замер после исправления.

**Инструменты курса** — ip, ss, ping, traceroute, mtr, dig, curl, tcpdump, Wireshark, openssl, nc, socat, iperf3, ethtool, nft, tc, strace и lsof.
