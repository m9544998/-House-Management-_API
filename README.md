
# Simple House Management API

A simple RESTful API built using Flask and SQLite to manage house records.

Users can:

- Add House
- View Houses
- Delete Houses

## Technologies Used

- Python 3
- Flask
- SQLite3
- REST API

---

##  Project Structure

```text
house-management-api/
│
├── app.py
├── house.db
├── README.md
└── requirements.txt
```
Install Flask:

```bash
pip install flask
```

Run project:

```bash
python app.py
```

Server:

```text
http://127.0.0.1:5000
```


---

## API Endpoints

| Method | Endpoint |
|---------|----------|
| POST | /houses |
| GET | /houses |
| DELETE | /houses/<id> |

---

## Add House

Request:

```json
{
 "owner_name":"Maheen"
}
```

Response:

```json
{
 "message":"House added"
}
```

---

##  View Houses

Request:

```http
GET /houses
```

Response:

```json
[
 {
  "id":1,
  "owner_name":"Maheen"
 }
]
```

---

## Delete House

Request:

```http
DELETE /houses/1
```

Response:

```json
{
 "message":"House deleted"
}
```

---

## Best Practices

- Input Validation
- Error Handling
---

##  Author

**Maheen Asad**

Flask • SQLite • REST API
