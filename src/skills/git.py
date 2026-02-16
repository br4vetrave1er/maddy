import os
import subprocess
from typing import Optional
import requests

class GitSkills:
    def sync_repo(self, project: str) -> str:
        """
        Clones or pulls the repository.
        Expected project format: 'owner/repo'
        """
        repo_name = project.split("/")[-1]
        work_dir = "/app/work"
        os.makedirs(work_dir, exist_ok=True)
        
        target_path = os.path.join(work_dir, repo_name)
        
        if not os.path.exists(target_path):
            print(f"Cloning {project} into {target_path}...")
            token = os.environ.get("GITHUB_TOKEN")
            if token:
                clone_url = f"https://x-access-token:{token}@github.com/{project}.git"
            else:
                clone_url = f"https://github.com/{project}.git"
            subprocess.run(["git", "clone", clone_url, target_path], check=True)
        else:
            print(f"Pulling latest changes in {target_path}...")
            subprocess.run(["git", "-C", target_path, "pull"], check=True)
            
        return target_path

    def create_pr(self, repo_path: str, title: str, body: str, head_branch: str) -> str:
        """Creates a PR using GitHub API."""
        try:
            remote_url = subprocess.check_output(
                ["git", "-C", repo_path, "remote", "get-url", "origin"], 
                text=True
            ).strip()
            
            if "github.com" in remote_url:
                parts = remote_url.replace(".git", "").split("/")
                owner = parts[-2].split(":")[-1]
                repo = parts[-1]
            else:
                return "Error: Not a GitHub repo"

            token = os.environ.get("GITHUB_TOKEN")
            if not token:
                return "Error: GITHUB_TOKEN not set"

            url = f"https://api.github.com/repos/{owner}/{repo}/pulls"
            headers = {
                "Authorization": f"token {token}",
                "Accept": "application/vnd.github.v3+json"
            }
            data = {
                "title": title,
                "body": body,
                "head": head_branch,
                "base": "main"
            }
            
            response = requests.post(url, headers=headers, json=data)
            if response.status_code == 201:
                return response.json()["html_url"]
            elif "A pull request already exists" in response.text:
                return f"PR already exists (checked {url})"
            else:
                return f"Failed to create PR: {response.text}"
                
        except Exception as e:
            return f"Error creating PR: {e}"
