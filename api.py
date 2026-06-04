import requests

def fetch_github_user(username):

    url = f"https://api.github.com/users/{username}"

    try:
        response = requests.get(url)

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as e:
        print("Error:", e)
        return None