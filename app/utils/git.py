import os
import subprocess

def auto_push_to_github():
    repo = os.getenv("GITHUB_REPO")
    token = os.getenv("GITHUB_TOKEN")
    os.system("git config --global user.email \"gpt-agent@offgridchoice.com\"")
    os.system("git config --global user.name \"Signal Agent\"")
    subprocess.run(["git", "add", "."], check=True)
    subprocess.run(["git", "commit", "-m", "Auto push from GPT agent"], check=True)
    subprocess.run(["git", "push"], check=True)