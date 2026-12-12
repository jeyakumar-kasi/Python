
# pip install memory_profiler psutil



import cProfile

def heavy_calculation():
    return sum(i * i for i in range(10_000_000))

# Profile just this function call
cProfile.run('heavy_calculation()')

# slow_code.py
@profile
def intensive_loops():
    arr = []
    for i in range(100_000):
        arr.append(i ** 2)
    return arr

if __name__ == "__main__":
    intensive_loops()



import time
from functools import wraps
from collections import defaultdict



def rate_limiter(max_req: int, window_range_secs: float):

    history = defaultdict(list)

    def decorator(func):
        def wraps(*args, **kwargs):

            url = kwargs.get('URL')
            current_time = time.time()
            timestamps = history[url]


            # Use Sliding window
            #1. Clean up history fall OUTSIDE of left side
            while timestamps and ((current_time - timestamps) > window_range_secs):
                timestamps.pop(0) # Remove from LEFT most

            #2. Check if exceeded the max. limit
            if len(timestamps) >= max_req:
                raise Exception('RateLimit Exceeded. REtry after some time')

            timestamps.append(current_time)
            return func(*args, **kwargs)
        return wraps
    return decorator

@rate_limiter(max_req=3, window_range_secs=5)
def runner(client_id, endpoint):
    print('Hitting API ....')

def run():
    try:
        return runner(client_id=123)
    except Exception as e:
        print('Retry Later')




python
from datetime import datetime, timedelta

logs = [
    "2026-10-15T10:00:00 host-a ERROR disk full",
    "2026-10-15T10:10:00 host-a ERROR disk full again",
    "2026-10-15T10:29:59 host-a ERROR timeout",
    "2026-10-15T10:30:00 host-a ERROR timeout",  # 30 min after first
    "2026-10-15T10:05:00 host-a INFO all good",
    "2026-10-15T09:00:00 host-b ERROR oom",
    "2026-10-15T11:00:00 host-b ERROR oom",
    "2026-10-15T10:00:00 host-c WARN slow",
    "garbage line",
    "not-a-date host-d ERROR boom",
]


def find_hosts_in_window(log_lines, window_minutes=30):
    # Step 1: Filter valid ERROR logs and parse them
    error_events = []
    for line in log_lines:
        parts = line.split(maxsplit=3)
        if len(parts) < 3 or parts[2] != "ERROR":
            continue

        try:
            # Quick ISO format check/parse
            dt = datetime.fromisoformat(parts[0])
            host = parts[1]
            error_events.append((dt, host))
        except ValueError:
            # Skips "not-a-date" or malformed timestamps safely
            continue

    # Step 2: Sort by timestamp to prepare for the sliding window
    error_events.sort(key=lambda x: x[0])

    # Step 3: Two-pointer sliding window to find the max distinct hosts
    max_hosts = set()
    window_duration = timedelta(minutes=window_minutes)

    left = 0
    from collections import Counter

    current_window_hosts = Counter()

    for right in range(len(error_events)):
        # Add the new right-hand event to the window
        right_time, right_host = error_events[right]
        current_window_hosts[right_host] += 1

        # Shrink the left side if the window size exceeds 30 minutes
        # Note: strict less-than depends on your definition of "within 30 mins"
        while right_time - error_events[left][0] >= window_duration:
            left_host = error_events[left][1]
            current_window_hosts[left_host] -= 1
            if current_window_hosts[left_host] == 0:
                del current_window_hosts[left_host]
            left += 1

        # Track the window that captures the most unique error hosts
        if len(current_window_hosts) > len(max_hosts):
            max_hosts = set(current_window_hosts.keys())

    return list(max_hosts)


# Execution
result = find_hosts_in_window(logs)
print("Hosts with errors in the densest 30-min window:", result)