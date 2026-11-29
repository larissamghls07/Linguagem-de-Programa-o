FROM python:3.12-slim

ENV DEBIAN_FRONTEND=noninteractive
WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3-tk \
    tzdata \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir tkcalendar

COPY . .

CMD ["python3", "cadastro.py"]
