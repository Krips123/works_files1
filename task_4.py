import requests

def get_user(username):
    url = f"https://api.github.com/users/{username}"
    data = requests.get(url).json()

    return f"""
Имя: {data.get('name')}
Репозитории: {data.get('public_repos')}
Подписчики: {data.get('followers')}
"""
