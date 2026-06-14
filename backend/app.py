import os
import redis
from flask import Flask, jsonify

app = Flask(__name__)

redis_host = os.getenv('REDIS_HOST', 'localhost')
redis_port = os.getenv('REDIS_PORT', 6379)
redis_password = os.getenv('REDIS_PASSWORD', '')

try:
    r = redis.Redis(
        host=redis_host, 
        port=redis_port, 
        password=redis_password,
        decode_responses=True,
        socket_connect_timeout=5
    )
    r.ping()
    print(f"Connected to Redis at {redis_host}:{redis_port}")
except Exception as e:
    print(f"Redis connection failed: {e}")

@app.route('/api/ping', methods=['GET'])
def ping():
    return jsonify({"status": "ok", "message": "Backend is running"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)