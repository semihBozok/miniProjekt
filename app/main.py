import requests

url = "http://target-server:8080/health"

try:
    response = requests.get(url, timeout=5)

    print("Status:", response.status_code)

    if url.startswith("https://"):
        print("HTTPS: Ja")
    else:
        print("HTTPS: Nein")

    print("Antwort:", response.json())

    security_headers = [
    "Strict-Transport-Security",
    "Content-Security-Policy",
    "X-Content-Type-Options",
    "X-Frame-Options"
    ]

    missing_headers = []

    for header in security_headers:
         if header not in response.headers:
             missing_headers.append(header)

         if missing_headers:
            print("Fehlende Security Header:")
            for header in missing_headers:
             print("-", header)
    else:
        print("Alle geprüften Security Header sind vorhanden.")


    total_checks = len(security_headers)
    passed_checks = total_checks - len(missing_headers)

    score_percent = int((passed_checks / total_checks) * 100)

    print()
    print("Security Summary")
    print("----------------")
    print(f"Passed checks: {passed_checks}/{total_checks}")
    print(f"Score: {score_percent}%")


    if score_percent >= 80:
        rating = "good"
    elif score_percent >= 50:
        rating = "medium"
    else:
        rating = "poor"

    print(f"Rating: {rating}")
except requests.exceptions.RequestException as error:
    print("Fehler beim Request:", error)