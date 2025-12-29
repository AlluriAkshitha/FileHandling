import time

cache = {}

def get_data(key):
    if key in cache:
        print("Cache hit ⚡")
        return cache[key]
    else:
        print("Cache miss 🐢 Fetching data...")
        time.sleep(2)  # simulate slow operation
        value = f"Data for {key}"
        cache[key] = value
        return value


# Testing
print(get_data("user1"))
print(get_data("user1"))
print(get_data("user2"))
