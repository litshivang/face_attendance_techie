# Face Attendance Microservice

A production-ready **Face Recognition Microservice** built with **FastAPI**, designed to integrate seamlessly with HRMS systems.
It enables **employee enrollment, recognition, update, and deletion** using face embeddings.

---

## 🚀 Overview

This service provides **face-based attendance capabilities** using a modern ML pipeline:

* Face Detection
* Face Alignment
* Embedding Generation (ArcFace - ONNX)
* Cosine Similarity Matching

Designed as a **scalable microservice**, it can integrate with systems like **Spring Boot (HRMS)** via REST APIs.

---

## 🧩 Key Features

###  Core Features

* Employee **Face Enrollment**
* Employee **Face Recognition**
* Employee **Update (with face verification)**
* Employee **Deletion**
* List all registered employees

---

###  Advanced Features

* 🔹 **Multi-image Enrollment**

  * Accepts multiple images per employee
  * Generates **robust averaged embeddings**

* 🔹 **Strict Face Validation**

  *  Rejects images with **no face**
  *  Rejects images with **multiple faces**
  *  Accepts only **single valid face**

* 🔹 **High Accuracy Recognition**

  * Uses **ArcFace ONNX model**
  * Cosine similarity-based matching

* 🔹 **Standardized API Response**

```json
{
  "responseCode": 200,
  "responseMessage": "Success",
  "success": true,
  "data": {}
}
```

* 🔹 **Optimized Performance**

  * ONNX Runtime (fast inference)
  * Lightweight OpenCV pipeline

---

###  Microservice Ready

* Eureka service registration (optional)
* REST-based integration
* Docker deployment ready

---

## 🏗️ Tech Stack

| Layer      | Technology         |
| ---------- | ------------------ |
| Backend    | FastAPI            |
| ML Model   | ArcFace (ONNX)     |
| Detection  | OpenCV DNN / MTCNN |
| DB         | PostgreSQL         |
| ORM        | SQLAlchemy (Async) |
| Runtime    | ONNX Runtime       |
| Deployment | Docker             |

---

## 📁 Project Structure

```
app/
│
├── api/                # API endpoints
├── core/               # config, response, exceptions
├── domain/             # ORM models
├── infrastructure/     # DB + repository layer
├── ml/                 # face pipeline, models
├── services/           # business logic
│
└── main.py             # entry point
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

```bash
git clone <repo_url>
cd face_attendance
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Setup Database

Create PostgreSQL DB:

```sql
CREATE DATABASE face_db;
```

Update `.env`:

```env
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/face_db
```

---

### 5️⃣ Model Setup

Place ArcFace model:

```
model/buffalo_l/glintr100.onnx
```

> Model is **not auto-downloaded** — must be added manually.

---

### 6️⃣ Run Application

```bash
uvicorn app.main:app --reload
```

---

### 7️⃣ API Docs

```
http://localhost:8000/docs
```

---

## 🧪 API Endpoints

---

### 🔹 1. Enroll Employee

**POST** `/enroll`

**Body (form-data):**

```
employee_id: EMP001
employee_name: John
files: image1.jpg
files: image2.png
files: image3.jpeg
```

**Response:**

```json
{
  "responseCode": 200,
  "responseMessage": "Employee enrolled successfully",
  "success": true,
  "data": {
    "images_processed": 3
  }
}
```

---

### 🔹 2. Recognize Employee

**POST** `/recognize`

**Body:**

```
file: image.jpg
```

---

### 🔹 3. Update Employee

**POST** `/update`

* Requires matching face
* Prevents unauthorized updates

---

### 🔹 4. Delete Employee

**DELETE** `/delete/{employee_id}`

---

### 🔹 5. List Employees

**GET** `/employees`

---

## 🧠 Recognition Logic

1. Extract embedding from input image
2. Compare with stored embeddings
3. Compute cosine similarity
4. Return best match above threshold

---

## ⚠️ Validation Rules

| Rule           | Behavior       |
| -------------- | -------------- |
| No face        | Rejected       |
| Multiple faces | Rejected       |
| Invalid image  | Skipped        |
| Low similarity | Not recognized |

---

## 🐳 Docker Deployment

### Build Image

```bash
docker build -t face-service .
```

### Run Container

```bash
docker run -p 8000:8000 face-service
```

---

## 🔗 Integration (HRMS)

* Can be integrated with:

  * Spring Boot (REST APIs)
  * API Gateway
  * Eureka Service Discovery

---

## 📌 Future Enhancements

* 🔸 Liveness Detection (Anti-spoof)
* 🔸 FAISS (fast similarity search)
* 🔸 GPU acceleration
* 🔸 Real-time camera streaming
* 🔸 Face clustering & analytics

---

## 👨‍💻 Author

Developed as a scalable **Face Recognition Microservice** for enterprise HRMS integration.

---
