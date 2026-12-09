import requests

missing_headers = []
security_headers = [
    "Strict-Transport-Security",
    "Content-Security-Policy",
    "X-Content-Type-Options",
    "X-Frame-Options"
    ]
def check_https(url, response):
    print("Status:", response.status_code)

    if url.startswith("https://"):
        print("HTTPS: Ja")
    else:
        print("HTTPS: Nein")

    print("Antwort:", response.json())

def check_security_headers(response):
    for header in security_headers:
        if header not in response.headers:
            missing_headers.append(header)

    if missing_headers:
        print("Fehlende Security Header:")
        for header in missing_headers:
            print("-", header)
    else:
        print("Alle geprüften Security Header sind vorhanden.")


def calculate_security_score():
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

def main():

    url = "http://target-server:8080/health"
    try:
        response = requests.get(url, timeout=5)
        check_https(url,response)
        check_security_headers(response)
        calculate_security_score()
    except requests.exceptions.RequestException as error:
        print("Fehler beim Request:", error)

if __name__ == "__main__":
    main()