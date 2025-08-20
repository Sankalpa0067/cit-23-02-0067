# Dockerized Flask + Postgres App

## 📌 Overview
This project demonstrates containerization with Docker.  
It runs two services:
- **Web (Flask)** → listens on port **5000**
- **Database (Postgres)** → listens on port **5432**, stores data in a persistent **named volume**

Each refresh of the app increments a counter stored in the database.

---

## ⚙️ Requirements
- Docker & Docker Compose installed
- Linux/Mac/WSL recommended (scripts use Bash)

---

## 🚀 How to Run

### 1. Prepare
```bash
./scripts/prepare-app.sh
