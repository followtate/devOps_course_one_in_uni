import os
import redis
from flask import Flask
app = Flask(__name__)
r = redis.Redis(
    host=os.getenv("REDIS_HOST", "redis"),
    port=6379,
    password=os.getenv("REDIS_PASSWORD"),
    decode_responses=True
)

@app.route("/health")
def health():
    return "ok\n"

@app.route("/")
def index():
    count = r.incr("visits")
    return f"Hello from Docker, Елин! Visits: {count}\n"
