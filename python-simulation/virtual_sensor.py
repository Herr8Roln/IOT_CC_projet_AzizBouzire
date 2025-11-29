import paho.mqtt.client as mqtt
import json
import time
import random

ACCESS_TOKEN = "YOUR_ACCESS_TOKEN"
BROKER = "demo.thingsboard.io"
PORT = 1883

client = mqtt.Client()
client.username_pw_set(ACCESS_TOKEN)
client.connect(BROKER, PORT, 60)

print("Connected to ThingsBoard!")

while True:
    temperature = round(random.uniform(20, 30), 2)
    humidity = round(random.uniform(40, 60), 2)

    payload = {
        "temperature": temperature,
        "humidity": humidity
    }

    client.publish("v1/devices/me/telemetry", json.dumps(payload))
    print("Data sent:", payload)

    time.sleep(5)
