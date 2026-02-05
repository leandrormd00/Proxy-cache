from flask import Flask, jsonify
import redis
import time
import os

app = Flask(__name__)

# Conexión a Redis (nombre del servicio en docker-compose)
redis_host = os.getenv("REDIS_HOST", "redis")
redis_port = 6379
cache = redis.Redis(host=redis_host, port=redis_port, decode_responses=True)

@app.route("/")
def index():
    key = "expensive_result"

    #1 Intentar obtener de Redis (CACHE NIVEL 2)
    cached_value = cache.get(key)
    if cached_value:
        return jsonify({
            "source": "redis-cache",
            "data": cached_value
        })

    #2 Simular proceso lento
    time.sleep(3)

    result = f"Resultado calculado a las {time.strftime('%H:%M:%S')}"

    #3 Guardar en Redis (TTL 60s)
    cache.setex(key, 60, result)

    return jsonify({
        "source": "api-calculation",
        "data": result
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
