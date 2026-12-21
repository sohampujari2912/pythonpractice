from concurrent.futures import ThreadPoolExecutor
import time
import urllib.request

urls = [
    "https://python.org",
    "https://pypi.org",
    "https://python.org",
    "https://python.org",
]


def fetch_url(url):
  with urllib.request.urlopen(url, timeout=5) as response:
    return f"{url}: {response.status} ({len(response.read())} bytes)"


start = time.time()

# Runs all 4 network requests concurrently
with ThreadPoolExecutor(max_workers=4) as executor:
  results = executor.map(fetch_url, urls)

for result in results:
  print(result)

print(f"Finished in {time.time() - start:.2f} seconds")
