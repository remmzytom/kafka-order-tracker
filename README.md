# StreamStore Kafka Demo

Practical Kafka event streaming project built with Python and Docker.

## What This Project Does

- Runs Kafka locally with Docker Compose
- Sends order events with a Python producer
- Reads order events with a Python consumer (`tracker.py`)

## Tech Stack

- Python 3.11
- `confluent-kafka`
- Docker Desktop
- Kafka (`confluentinc/cp-kafka:7.8.3`)

## Project Files

- `docker-compose.yaml` - Kafka container setup
- `producer.py` - publishes order events to topic `orders`
- `tracker.py` - consumes and prints order events from topic `orders`

## Prerequisites

1. Docker Desktop is installed and running
2. Python virtual environment exists at `.venv`
3. `confluent-kafka` is installed in the virtual environment

## Run Kafka

From the project root:

```powershell
docker compose up -d
docker compose ps
```

You should see container `kafka` in `Up` status.

## Run the Consumer (Tracker)

Open Terminal 1:

```powershell
.venv\Scripts\python.exe tracker.py
```

Expected startup output:

```text
consumer is running and subscribed to orders topic
```

## Run the Producer

Open Terminal 2:

```powershell
.venv\Scripts\python.exe producer.py
```

Producer output example:

```text
delivered  {"order_id": "...", "user": "kenji", "item": "yogurt bowl", "quantity": 10}
```

Consumer output example:

```text
received order: 10 x yogurt bowl from kenji
```

## View Topic Info (Optional)

```powershell
docker exec -it kafka kafka-topics --bootstrap-server localhost:9092 --describe --topic orders
```

## Common Notes

- If consumer seems to "hang", it is waiting for new messages (normal behavior).
- `Ctrl+C` stops the consumer.
- `docker: command not found` means you ran `docker ...` inside the container. Run Docker commands from your host terminal (`PS C:\...>`).

## Stop Kafka

```powershell
docker compose down
```
