import requests
import time

URL = "http://127.0.0.1:5000/?algorithm=sliding"

NUMBER_OF_REQUESTS = 100


def load_test():
    start = time.time()

    success = 0
    blocked = 0

    for _ in range(NUMBER_OF_REQUESTS):

        response = requests.get(URL)

        if response.status_code == 200:
            success += 1
        else:
            blocked += 1

    end = time.time()

    print("=" * 40)
    print("LOAD TEST RESULTS")
    print("=" * 40)
    print(f"Total Requests : {NUMBER_OF_REQUESTS}")
    print(f"Allowed        : {success}")
    print(f"Blocked        : {blocked}")
    print(f"Time Taken     : {end - start:.3f} seconds")
    print(f"Average Time   : {(end-start)/NUMBER_OF_REQUESTS:.4f} seconds")
    print("=" * 40)


if __name__ == "__main__":
    load_test()