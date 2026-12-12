FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY requirements.txt . 

RUN pip install --no-cache-dir -r requirements.txt

COPY src/ ./src/
COPY tests/ ./tests/
COPY chatbot_project/ ./chatbot_project/
COPY chatbot/ ./chatbot/
COPY manage.py ./manage.py

CMD ["python", "-m", "src.main"]