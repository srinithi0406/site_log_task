# Automated User & Site Provisioning Log

## Project Overview

This project implements a **Flask-based backend API** that simulates an **automated WordPress site provisioning log system**.

The system allows users to submit provisioning requests and automatically generates a **unique request ID** and **timestamp**, storing all records in a **SQLite database**.

The application also includes:

- REST API endpoints for provisioning requests
- Retrieval of provisioning logs
- Basic UI for submitting and viewing requests
- Docker containerization for easy deployment

---

## Features Implemented

- REST API to create provisioning requests
- SQLite database storage
- Automatic **UUID generation** for each request
- Automatic **UTC timestamp generation**
- API endpoints to retrieve provisioning logs
- Basic UI to submit requests and view logs
- Input validation for email and WordPress version
- Docker containerization

---

## Tech Stack

- **Python 3.11**
- **Flask**
- **SQLAlchemy**
- **SQLite**
- **Docker**
- **HTML + CSS** (basic UI)

---

## Project Structure

```
SITE_LOG
│
├── app
│   ├── static
│   │   └── style.css
│   │
│   ├── templates
│   │   ├── index.html
│   │   └── logs.html
│   │
│   ├── instance
│   │   └── provision_logs.db
│   │
│   ├── app.py
│   ├── db.py
│   ├── models.py
│   ├── routes.py
│   └── validators.py
│
├── Dockerfile
├── requirements.txt
├── README.md
└── .gitignore
```

---


## API Endpoints

### 1. Health Check

**GET**

```
/health
```

Response

```json
{
  "status": "API running"
}
```

---

### 2. Create Provisioning Request

**POST**

```
/provision
```

Request Body

```json
{
  "username": "Riya",
  "email": "riya123@gmail.com",
  "wordpress_version": "6.4"
}
```

Response

```json
{
  "message": "Provisioning request logged successfully",
  "request_id": "bf4c37a4-f0a2-4700-afd3-52fcf661a6d5",
  "timestamp": "2026-03-03T11:52:47"
}
```

---

### 3. Get All Logs

**GET**

```
/logs
```

Returns all provisioning records stored in the database.

---

### 4. Get Specific Log

**GET**

```
/logs/<request_id>
```

Returns details for a specific provisioning request.

Example

```
/logs/bf4c37a4-f0a2-4700-afd3-52fcf661a6d5
```

---

## Web Interface

A simple web interface is included.

### Submit Request

```
/
```

Users can submit:

- Username
- Email
- WordPress Version

---

### View Logs

```
/logs-view
```

Displays all provisioning logs in a table format.

---

## Running with Docker

### 1. Build Docker Image

```bash
docker build -t site-log-app .
```

---

### 2. Run Docker Container

```bash
docker run -p 5000:5000 site-log-app
```

---

### 3. Access Application

Open in browser:

```
http://localhost:5000
```

---

## Running the Project Locally

### 1. Clone the Repository

```bash
git clone <repository-url>
cd SITE_LOG
```

---

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate it:

Mac/Linux

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Run the Application

```bash
python -m app.app
```

The server will start at:

```
http://127.0.0.1:5000
```

---


## Database

The application uses **SQLite**.

The database file is automatically created at:

```
app/instance/provision_logs.db
```

Each provisioning request stores:

- ID
- Request ID (UUID)
- Username
- Email
- WordPress Version
- Timestamp

---

## Example Workflow

1. Submit provisioning request via API or UI
2. Backend generates:
   - Unique request ID
   - Timestamp
3. Data is stored in SQLite database
4. Logs can be retrieved via API or UI

---
