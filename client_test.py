import requests

url = "http://127.0.0.1:8000/predict"

data = {
    "CGPA": 8.5,
    "Aptitude": 85,
    "Communication": 80,
    "Internships": 2,
    "Technical_Skills": 90
}

response = requests.post(url, json=data)

print("Status Code:", response.status_code)
print("Response:", response.json())