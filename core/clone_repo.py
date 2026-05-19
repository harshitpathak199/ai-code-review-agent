import os
import shutil
import stat
from git import Repo
from urllib.parse import urlparse


def validate_github_url(repo_url):
    """
    Validate GitHub repository URL.
    """
    parsed = urlparse(repo_url)

    # Allow github.com and www.github.com
    if parsed.netloc not in ["github.com", "www.github.com"]:
        return False

    # Ensure URL has owner/repository structure
    path_parts = parsed.path.strip("/").split("/")

    if len(path_parts) < 2:
        return False

    return True


def remove_readonly(func, path, exc_info):
    """
    Handle Windows permission issues when deleting folders.
    """
    os.chmod(path, stat.S_IWRITE)
    func(path)


def clone_repository(repo_url):
    """
    Clone repository into temp_repos folder.
    """
    if not validate_github_url(repo_url):
        raise ValueError("Invalid GitHub repository URL")

    repo_name = repo_url.rstrip("/").split("/")[-1]
    clone_path = os.path.join("temp_repos", repo_name)

    # Delete old clone if exists
    if os.path.exists(clone_path):
        shutil.rmtree(clone_path, onerror=remove_readonly)

    Repo.clone_from(repo_url, clone_path)

    return clone_path