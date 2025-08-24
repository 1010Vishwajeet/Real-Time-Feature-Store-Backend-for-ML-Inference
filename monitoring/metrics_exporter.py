import time
from prometheus_client import start_http_server, Summary, Gauge
import random

# Metric: time taken for feature request in seconds
REQUEST_TIME = Summary('feature_store_request_processing_seconds', 'Time spent processing feature requests')

# Metric: TTL cache hit rate
CACHE_HIT_RATE = Gauge('feature_store_cache_hit_ratio', 'Cache hit ratio for TTL cache')

# Metric: Database load reduction (mocked)
DB_LOAD_REDUCTION = Gauge('feature_store_db_load_reduction_percent', 'Percentage reduction in database load')

@REQUEST_TIME.time()
def process_request():
    time.sleep(random.uniform(0.05, 0.15))  # simulate latency
    hit_ratio = random.uniform(0.7, 0.95)
    db_saving = random.uniform(65, 75)
    CACHE_HIT_RATE.set(hit_ratio)
    DB_LOAD_REDUCTION.set(db_saving)

if __name__ == '__main__':
    start_http_server(9100)
    print("Metrics exporter started on port 9100")
    while True:
        process_request()
        time.sleep(1)
