# Git Skills

Provides functions for interacting with Git repositories.

## Implementation
- **File**: `src/skills/git.py`

## Functions

### `clone_repo`
- **Args**: `repo_url: str`, `branch: str = None`
- **Description**: Clones a remote repository to the local workspace.

### `create_branch`
- **Args**: `branch_name: str`
- **Description**: Creates and checks out a new branch.

### `commit_and_push`
- **Args**: `message: str`
- **Description**: Commits all changes and pushes to the current branch.

### `create_pr`
- **Args**: `title: str`, `body: str`, `base: str = "main"`
- **Description**: Creates a Pull Request on GitHub. Requires `GITHUB_TOKEN`.
