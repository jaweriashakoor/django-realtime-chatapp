# 💬 Secure Real-time Chat Application

![Django](https://img.shields.io/badge/Django-5.1-092e20?logo=django&style=flat-square)
![Channels](https://img.shields.io/badge/Django--Channels-WebSockets-orange?style=flat-square)
![JWT](https://img.shields.io/badge/JWT-Authentication-black?logo=json-web-tokens&style=flat-square)
![Redis](https://img.shields.io/badge/Redis-Layer-red?logo=redis&style=flat-square)

---

## 🔍 Project Overview

A robust **asynchronous chat system** built with Django Channels. This project implements a secure backend where users can communicate in real-time. It features a custom **JWT Authentication Middleware** for WebSockets, ensuring that only verified users can connect to chat rooms.

> 💡 **Key Achievement:** Successfully integrated an ASGI server (Daphne) with a token-based handshake to secure stateful WebSocket connections.

---

## ✨ Features

- ⚡ **Real-time Messaging** – Instant communication using WebSockets and Redis channel layers.
- 🔒 **JWT Security** – Custom middleware to decode and validate `Authorization: Bearer <token>` during the WebSocket handshake.
- 🗄️ **Persistent Storage** – Messages and Conversations are saved in a relational database with foreign key constraints.
- 🛡️ **Data Integrity** – Automated handling of "Anonymous" senders and system messages in the Django Admin.
- 🚀 **ASGI Ready** – Configured with Daphne for high-concurrency asynchronous performance.

---

## 🛠️ Tech Stack

- **Framework:** Django 5.1 & Django Rest Framework (DRF)
- **Async Engine:** Django Channels & Daphne
- **Authentication:** SimpleJWT (Customized for WebSockets)
- **Database:** SQLite (Development) / PostgreSQL (Production ready)
- **Communication:** Redis (Channel Layer)

---

## 📦 Installation & Usage

1. **Clone the repository**  
```bash
git clone [https://github.com/jaweriashakoor/django-realtime-chatapp.git](https://github.com/jaweriashakoor/django-realtime-chatapp.git)
cd django-realtime-chatapp
