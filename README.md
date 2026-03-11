# AI Prompt Router

A simple **AI-powered prompt routing system** that classifies user intent and routes prompts to the correct response generator.

---

## Features

* Intent classification using an LLM
* Routes prompts to different domains:

  * Code
  * Writing
  * Data
  * Career
* CLI interface for interaction
* Logging system
* Test suite
* Docker containerization

---

## Project Structure

```
prompt-router
│
├── app
│   ├── main.py
│   ├── router.py
│   ├── utils.py
│   ├── prompts.py
│   └── __init__.py
│
├── tests
│   └── test_messages.py
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
├── route_log.jsonl
└── README.md
```

---

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 2. Add Environment Variables

Create a `.env` file in the project root.

```
GROQ_API_KEY=your_api_key_here
```

---

## Run the Application

```bash
python -m app.main
```

Example:

```
You: how do i sort a list in python
Intent: code
AI: <response>
```

---

## Run Tests

```bash
python -m tests.test_messages
```

---

## Docker

### Build Docker Image

```bash
docker build -t prompt-router .
```

### Run Docker Container

```bash
docker run -it --env-file .env prompt-router
```

---

## Example Intents

| Prompt                       | Intent  |
| ---------------------------- | ------- |
| How to sort a list in Python | code    |
| Rewrite this sentence        | writing |
| What is a pivot table        | data    |
| Interview tips               | career  |

---

## Logging

All prompts and responses are saved in:

```
route_log.jsonl
```

Example log entry:

```
{
  "user_message": "how do i sort a list in python",
  "intent": "code",
  "confidence": 0.99
}
```

---

## Technologies Used

* Python
* Groq API
* Docker
* CLI Interface
