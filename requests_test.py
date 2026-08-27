import requests

headers = {
    "X-My-Name": "Sophia",
    "X-Course": "Python"
}

response = requests.get(
    "https://httpbin.org/headers",
    headers=headers
)

print(response.status_code)
print(response.json())