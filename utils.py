import json

def display_user(data):

    print("\nGitHub User Details")
    print("-" * 30)

    print("Name:", data.get("name"))
    print("Bio:", data.get("bio"))
    print("Followers:", data.get("followers"))
    print("Following:", data.get("following"))
    print("Repos:", data.get("public_repos"))
    print("Location:", data.get("location"))

def save_to_json(data):

    with open("user_data.json", "w") as file:
        json.dump(data, file, indent=4)