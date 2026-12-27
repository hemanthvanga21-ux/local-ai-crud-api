# Local AI CRUD API

A self-hosted, local AI-powered REST API built with **FastAPI**, **Uvicorn**, and **SQLite**, providing full **CRUD (Create, Read, Update, Delete)** operations for managing AI prompts and responses locally without relying on external cloud APIs.

![FastAPI](https://img.shields.io/badge/FastAPI-0.1.0-009688?style=flat&logo=fastapi)
![OpenAPI](https://img.shields.io/badge/OpenAPI-3.1-6BA539?style=flat&logo=openapiinitiative)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?style=flat&logo=sqlite)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat&logo=python)

---

## Features

- **Local AI Inference:** Send prompts to a local AI endpoint (`POST /ai/ask`) and receive real-time responses.
- **Persistent History Storage:** Automatically saves every prompt and AI response to a local SQLite database (`history.db`).
- **Full CRUD Support:** Create, retrieve all records, fetch individual entries by ID, update existing entries, and delete records.
- **Interactive API Docs:** Built-in Swagger UI (`/docs`) following the OpenAPI 3.1 specification for instant testing and verification.
- **CORS Enabled:** Configured with Cross-Origin Resource Sharing headers for seamless frontend integration.

---

## Repository Structure

```text
local-ai-crud-api/
├── app/                                # FastAPI application source code & routes
├── history.db                          # SQLite database storing prompt/response history
├── Local_AI_CRUD_API_Swagger_UI.pdf    # Complete Swagger UI test & verification screenshots
└── README.md                           # Project documentation
```

---

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/health` | Check API server status (`online`) |
| `POST` | `/ai/ask` | Submit a prompt to the local AI and save the response |
| `GET` | `/history` | Retrieve all saved prompt/response history items |
| `GET` | `/history/{item_id}` | Retrieve a single history item by its ID |
| `PUT` | `/history/{item_id}` | Update the prompt and response of an existing item |
| `DELETE` | `/history/{item_id}` | Delete a specific history item by its ID |

---

## Example Usage

### 1. Health Check
```bash
curl -X GET "[http://127.0.0.1:8000/health](http://127.0.0.1:8000/health)" -H "accept: */*"
```

### 2. Ask AI (`POST /ai/ask`)
```bash
curl -X POST "[http://127.0.0.1:8000/ai/ask](http://127.0.0.1:8000/ai/ask)" \
  -H "accept: */*" \
  -H "Content-Type: application/json" \
  -d '{"id": "1", "prompt": "hello ai", "response": ""}'
```

### 3. Update History Item (`PUT /history/{item_id}`)
```bash
curl -X PUT "[http://127.0.0.1:8000/history/5](http://127.0.0.1:8000/history/5)" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "updated prompt", "response": "updated response"}'
```

### 4. Delete History Item (`DELETE /history/{item_id}`)
```bash
curl -X DELETE "[http://127.0.0.1:8000/history/1](http://127.0.0.1:8000/history/1)" -H "accept: */*"
```

---

## Running Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/hemanthvanga21-ux/local-ai-crud-api.git](https://github.com/hemanthvanga21-ux/local-ai-crud-api.git)
   cd local-ai-crud-api
   ```

2. **Install dependencies:**
   ```bash
   pip install fastapi uvicorn sqlalchemy
   ```

3. **Start the FastAPI server:**
   ```bash
   uvicorn app.main:app --reload
   ```

4. **Open Swagger UI in your browser:**
   ```text
   [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
   ```

---

## API Verification

All 6 endpoints (`GET`, `POST`, `PUT`, `DELETE`) have been tested and verified via Swagger UI. View the complete request/response documentation here:
- [Local_AI_CRUD_API_Swagger_UI.pdf](./Local_AI_CRUD_API_Swagger_UI.pdf)

---

## Author

**Vanga Hemanth Reddy**  
- GitHub: [@hemanthvanga21-ux](https://github.com/hemanthvanga21-ux)  
- Portfolio: [hemanthvanga.tech](https://hemanthvanga.tech)
