FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY organize.py .
COPY test-files ./test-files

CMD ["python", "organize.py", "test-files"]