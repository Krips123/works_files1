import requests

def check_sites():
    urls = [
        "https://github.com/",
        "https://www.binance.com/en",
    ]

    result = ""

    for url in urls:
        try:
            r = requests.get(url)
            result += f"{url} - {r.status_code}\n"
        except:
            result += f"{url} - ошибка\n"

    return result
