# Problem 6: Access Log Time Window
# Alert if 3+ login attempts within 5-minute window using deque.

from collections import deque

def check_logins(timestamps, window_minutes=5, threshold=3):
    dq = deque()
    for ts in timestamps:
        dq.append(ts)
        while dq and dq[-1] - dq[0] > window_minutes:
            dq.popleft()
        if len(dq) >= threshold:
            print("Alert: Multiple login attempts detected")
            return
    print("No suspicious activity.")

# timestamps in minutes from midnight
check_logins([720, 722, 724])  # 12:00, 12:02, 12:04
