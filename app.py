import os
import socket

import redis
from flask import Flask

app = Flask(__name__)

# Kết nối Redis qua tên service "redis" trong docker-compose
r = redis.Redis(host=os.getenv("REDIS_HOST", "redis"), port=6379, decode_responses=True)


@app.route("/")
def index():
    try:
        visits = r.incr("visits")
    except redis.RedisError:
        visits = "N/A (không kết nối được Redis)"

    return f"""
    <h1>Hello Flask trong Docker</h1>
    <p>Trương Hoàng Đăng Khoa - DH52300896 - D23_TH06</p>
    <p>Số lần truy cập: <b>{visits}</b></p>
    <p>Container: {socket.gethostname()}</p>
    """


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
