from api import fetch_github_user
from utils import display_user, save_to_json

username = input("Enter GitHub username: ")

data = fetch_github_user(username)

if data:

    display_user(data)

    filtered_data = {
    "name": data.get("name"),
    "bio": data.get("bio"),
    "followers": data.get("followers"),
    "following": data.get("following"),
    "repos": data.get("public_repos"),
    "location": data.get("location")
}

save_to_json(filtered_data)
print("\nData saved successfully!")