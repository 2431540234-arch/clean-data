FROM python:3.11-slim

WORKDIR /app

# libpq cho psycopg, build-essential cho vài package binary
RUN apt-get update \
    && apt-get install -y --no-install-recommends libpq-dev gcc \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

RUN sed -i 's/$//' start.sh && chmod +x start.sh

CMD ["sh", "start.sh"]
