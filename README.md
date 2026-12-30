<h1 align="center">LeadFlow CRM</h1>

<p align="center">
  Lightweight CRM REST API for business automation
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI">
  <img src="https://img.shields.io/badge/SQLAlchemy-D71F00?style=flat-square" alt="SQLAlchemy">
  <img src="https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white" alt="SQLite">
  <img src="https://img.shields.io/badge/Status-In%20Development-orange?style=flat-square" alt="Status">
</p>

<p align="center">
  <a href="#english-version">
    <img src="https://flagcdn.com/w40/gb.png" width="24" alt="English">
    English
  </a>
  &nbsp;|&nbsp;
  <a href="#русская-версия">
    <img src="https://flagcdn.com/w40/ru.png" width="24" alt="Русский">
    Русский
  </a>
</p>

---

## English Version

### Overview

LeadFlow CRM is a backend application designed to simplify
customer lead management for small businesses.

The project focuses on REST API architecture, database
integration, data validation, and maintainable backend
development.

### Features

- Customer lead management
- CRUD operations
- Persistent database storage
- Request data validation
- HTTP error handling
- Interactive API documentation
- Filtering by status
- Search by name and contact details
- Lead pagination
- Data analytics
- Business logic for application status

### Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Core programming language |
| FastAPI | REST API framework |
| SQLAlchemy | Database ORM |
| SQLite | Database |
| Pydantic | Data validation |
| Uvicorn | ASGI server |

### API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/leads` | Create a lead |
| GET | `/leads` | Get all leads |
| GET | `/leads/stats` | Get statistics about leads |
| GET | `/leads/{id}` | Get a specific lead |
| PATCH | `/leads/{id}` | Update a lead |
| DELETE | `/leads/{id}` | Delete a lead |

### Getting Started

#### Create virtual environment

Linux / MacOS:

```bash
python3 -m venv venv
```

Windows:

```bash
python -m venv venv
```

If the command above did not work because Python is not installed, use this command instead:

```bash
py -3.12 -m venv venv
```

#### Activate your virtual environment

Commands vary slightly across different operating systems and terminals, so please use the commands applicable to your specific devices:

- Linux / MacOS:

  ```bash
  source venv/bin/activate
  ```

- Windows:
  - PowerShell:

    ```bash
    venv\Sciprts\activate
    ```
  - GitBash:
  
    ```bash
    source venv/Scripts/activate
    ```

#### Install dependencies

```bash
pip install -r requirements.txt
```

#### Run the application

```bash
uvicorn app.main:app --reload
```

#### API Documentation

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

### Roadmap

- [x] Core REST API
- [x] Database integration
- [x] Data validation
- [x] Error handling
- [ ] Automated testing
- [ ] JWT authentication
- [ ] PostgreSQL integration
- [ ] Telegram bot integration
- [ ] Web dashboard
- [ ] Docker support

### Project Goals

This project is being developed to explore backend
engineering, business process automation, and scalable
application architecture.


## Русская версия

### Обзор

LeadFlow CRM — это бэкенд-приложение, призванное упростить управление потенциальными клиентами для малого бизнеса.

Проект сосредоточен на архитектуре REST API, интеграции с базами данных, проверке данных и разработке бэкенда, пригодного для дальнейшего сопровождения.

### Возможности

- Управление потенциальными клиентами
- Операции CRUD
- Постоянное хранение в БД SQLite
- Проверка достоверности данных запроса
- Обработка ошибок HTTP
- Интерактивная документация API
- Фильтрация по статусу
- Поиск по имени и контактам
- Пагинация лидов
- Аналитика данных
- Бизнес-логика для статуса заявки

### Технический стек

| Технология | Цель |
|------------|---------|
| Python | Основной язык программирования |
| FastAPI | Фреймворк для REST API |
| SQLAlchemy | ORM Базы данных |
| SQLite | База данных |
| Pydantic | Валидатор данных |
| Uvicorn | Сервер ASGI |


### Эндпоинты API

| Метод | Эндпоинт | Описание |
|--------|----------|-------------|
| POST | `/leads` | Создать нового клиента |
| GET | `/leads` | Получить всех клиентов |
| GET | `/leads/stats` | Получить статистику по заявкам |
| GET | `/leads/{id}` | Получить конкретного клиента |
| PATCH | `/leads/{id}` | Обновить данные клиента |
| DELETE | `/leads/{id}` | Удалить клиента |

### Начните работу

#### Создайте виртуальное окружение

Linux / MacOS:

```bash
python3 -m venv venv
```

Windows:

```bash
python -m venv venv
```

Если команда выше не сработала по причине неустановленного Python, то воспользуйтесь командой:

```bash
py -3.12 -m venv venv
```

#### Активируйте виртуальное окружение

В разных OC и терминалах команды немного отличаются, так что используйте команды, применимые для ваших устройств:

- Linux / MacOS:

  ```bash
  source venv/bin/activate
  ```

- Windows:
  - PowerShell:

    ```bash
    venv\Sciprts\activate
    ```
  - GitBash:

    ```bash
    source venv/Scripts/activate
    ```

#### Установите зависимости

```bash
pip install -r requirements.txt
```

#### Запусти приложение

```bash
uvicorn app.main:app --reload
```

#### Документация API

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

### Роадмап

- [x] Базовый REST API
- [x] Интеграция с базой данных
- [x] Валидация данных
- [x] Обработка ошибок
- [ ] Автоматизированные тесты
- [ ] Авторизация JWT
- [ ] Интеграция с PostgreSQL
- [ ] Интеграция с Telegram ботом
- [ ] Веб-дашборд
- [ ] Поддержка работы с Docker

### Цели Проекта

Этот проект разрабатывается для изучения бэкэнд-разработки, автоматизации бизнес-процессов и архитектуры масштабируемых проектов и приложений