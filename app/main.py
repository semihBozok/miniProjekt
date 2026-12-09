import requests

url = input("Bitte URL eingeben: ")

try:
    response = requests.get(url, timeout=5)

    print("Status:", response.status_code)

    if url.startswith("https://"):
        print("HTTPS: Ja")
    else:
        print("HTTPS: Nein")

except requests.exceptions.RequestException as error:
    print("Fehler beim Request:", error)