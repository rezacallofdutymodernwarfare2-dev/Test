import requests

url1 = "http://127.0.0.1:8000/file/"

response1 = requests.get(url1)

print("File Status:", response1.status_code)
print("File Name:", response1.headers.get('Content-Disposition'))

if response1.status_code == 200:

    with open("received_file.txt", "wb") as file:
        file.write(response1.content)

    print("File received successfully!")

url2 = "http://127.0.0.1:8000/http/"

params = {
    'name': 'Reza',
    'age': 20
}

response2 = requests.get(url2, params=params)

print("HTTP Status:", response2.status_code)
print("HTTP Response:", response2.text)

url = "http://127.0.0.1:8000/receive-user/"

user_data = {
    "first_name": "Ali",
    "last_name": "Ahmadi",
    "email": "ali@gmail.com"
}

response = requests.post(
    url,
    json=user_data
)

print("Status Code:", response.status_code)

print("Response JSON:")
print(response.json())