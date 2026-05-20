from fastapi import FastAPI, Response
from api.models import SensorData
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import time
import os

app = FastAPI()

INFLUX_URL = os.getenv("INFLUX_URL", "http://influxdb:8086")
INFLUX_TOKEN = "mytoken123"
INFLUX_ORG = "iot-org"
INFLUX_BUCKET = "iot-bucket"

client = InfluxDBClient(url=INFLUX_URL, token=INFLUX_TOKEN, org=INFLUX_ORG)
write_api = client.write_api(write_options=SYNCHRONOUS)

requests_total = Counter("requests_total", "Total number of requests received")
request_duration = Histogram("request_duration_seconds", "Request duration in seconds")

@app.get("/")
def root():
    return {"status": "IoT Security Pipeline running"}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

@app.post("/data")
def receive_data(data: SensorData):
    start = time.time()
    requests_total.inc()

    point = Point("sensor_data") \
        .tag("device_id", data.device_id) \
        .field("temperature", data.temperature) \
        .field("humidity", data.humidity)
    write_api.write(bucket=INFLUX_BUCKET, org=INFLUX_ORG, record=point)

    duration = time.time() - start
    request_duration.observe(duration)

    print(f"Saved to InfluxDB: {data}")
    return {"status": "ok", "received": data}
