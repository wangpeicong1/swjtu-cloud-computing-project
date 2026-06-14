import requests
import threading
import time
import random

url = "http://123.249.30.242:30080/api/ping"

def heavy_load():
    while True:
        try:
            # 连续发送请求，不休息
            for _ in range(50):
                requests.get(url, timeout=1)
        except:
            pass

# 启动 500 个并发线程
print("启动 500 个并发线程...")
for i in range(500):
    t = threading.Thread(target=heavy_load)
    t.daemon = True
    t.start()

print("高强度压测中... 按 Ctrl+C 停止")
time.sleep(180)  # 运行 3 分钟