import time

requests = {}   # {user_id: [timestamps]}
RATE_LIMIT = 3  # max requests
WINDOW = 10     # seconds

def allow_request(user_id):
    now = time.time()

    if user_id not in requests:
        requests[user_id] = []

    # remove old timestamps
    requests[user_id] = [
        t for t in requests[user_id]
        if now - t < WINDOW
    ]

    if len(requests[user_id]) < RATE_LIMIT:
        requests[user_id].append(now)
        return True
    return False


# Testing
user = "vaishu"

for i in range(5):
    if allow_request(user):
        print("Request allowed ✅")
    else:
        print("Rate limit exceeded 🚫")
    time.sleep(1)
