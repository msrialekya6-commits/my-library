import os
from git import Repo
from github import Github, Auth

# ---- Settings ----
PROJECT_PATH = r"C:\path\to\my-library"
REPO_NAME = "my-library"
COMMIT_MESSAGE = "Initial commit"
PRIVATE = False

token = os.environ["GITHUB_TOKEN"]

# 1. Create the repo on GitHub (or reuse it if it exists)
gh = Github(auth=Auth.Token(token))
user = gh.get_user()

try:
    gh_repo = user.get_repo(REPO_NAME)
    print("Repo already exists on GitHub, reusing it.")
except Exception:
    gh_repo = user.create_repo(REPO_NAME, private=PRIVATE)
    print("Created repo on GitHub.")

# 2. Open or initialize the local repo
repo = Repo.init(PROJECT_PATH)

# 3. Stage and commit (only if there are changes)
repo.git.add(A=True)
if not repo.head.is_valid() or repo.is_dirty():
    repo.index.commit(COMMIT_MESSAGE)
    print("Committed changes.")
else:
    print("Nothing to commit.")

# 4. Make sure the branch is called main
repo.git.branch("-M", "main")

# 5. Add the remote (token embedded for authentication)
remote_url = f"https://{token}@github.com/{user.login}/{REPO_NAME}.git"
if "origin" in [r.name for r in repo.remotes]:
    repo.remotes.origin.set_url(remote_url)
else:
    repo.create_remote("origin", remote_url)

# 6. Push
repo.remotes.origin.push(refspec="main:main", set_upstream=True)
print(f"Pushed! https://github.com/{user.login}/{REPO_NAME}")