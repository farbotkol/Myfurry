import os
import openai
import requests

openai.api_key = os.environ.get("OPENAI_API_KEY")


def ask_openai(prompt):
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=50
    )
    return response.choices[0].message['content']


def create_repo(repo_name):
    token = os.environ.get("GITHUB_TOKEN")
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github+json"
    }
    data = {
        "name": repo_name,
        "auto_init": True,
        "private": False
    }
    resp = requests.post("https://api.github.com/user/repos", headers=headers, json=data)
    if resp.status_code == 201:
        print(f"Repository '{repo_name}' created successfully.")
    else:
        print(f"Failed to create repository: {resp.status_code} {resp.text}")


if __name__ == "__main__":
    prompt = "Suggest a creative GitHub repository name"
    repo_name = ask_openai(prompt).strip().replace(" ", "-")
    print(f"Using repo name: {repo_name}")
    create_repo(repo_name)
