
import sys
import platform
import time

def loyal_customers(buyers, min_orders):
    result = []
    for b in buyers:
        if buyers.count(b) >= min_orders and b not in result:
            result.append(b)
    result.sort()
    return result
def loyal_customers_fast(buyers, min_orders):
    counts = {}
    for b in buyers:
        counts[b] = counts.get(b, 0) + 1
    result = []
    for b, count in counts.items():
        if count >= min_orders:
            result.append(b)
    result.sort()
    return result
buyers = [f"KH{i:05d}" for i in range(50000)]
min_orders = 0

print("Python:", sys.version)
print("Máy tính:", platform.platform())

start = time.perf_counter()
result1 = loyal_customers(buyers, min_orders)
time1 = time.perf_counter() - start

start = time.perf_counter()
result2 = loyal_customers_fast(buyers, min_orders)
time2 = time.perf_counter() - start

print("Hàm 1:", time1, "giây")
print("Hàm 2:", time2, "giây")
print("Hai kết quả giống nhau:", result1 == result2)
