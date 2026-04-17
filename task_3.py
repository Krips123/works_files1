import requests

def get_all_currency():
    url = "https://www.cbr-xml-daily.ru/daily_json.js"
    data = requests.get(url).json()

    result = ""
    for code, val in data["Valute"].items():
        result += f"{code}: {val['Value']}\n"

    return result
