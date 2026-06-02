FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY organize.py .

RUN mkdir /data

CMD ["python", "organize.py", "/data"]