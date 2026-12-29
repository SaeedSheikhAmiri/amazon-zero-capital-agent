"""Auto-publish workspace/dist to GitHub Pages using only the standard library.

The target repo must be a dedicated public repo (the agent replaces the whole tree of the branch).
Token: a GitHub token with 'repo'/'Contents: read & write' and 'Pages: read & write' (classic: repo + workflow
not needed; Pages enablement may require the repo to be public).
"""

from __future__ import annotations

import base64
import json
import urllib.error
import urllib.request
from pathlib import Path

API = "https://api.github.com"


class PublishError(RuntimeError):
    pass


def _request(method: str, path: str, token: str, payload: dict | None = None, timeout: int = 60, allow_404: bool = False):
    url = path if path.startswith("http") else API + path
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "amazon-zero-capital-agent/0.2",
    }
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", "replace")
            return resp.status, (json.loads(raw) if raw.strip() else None)
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", "replace")[:400]
        code = exc.code
        exc.close()
        if allow_404 and code in (404, 409):  # 409 = empty repository
            return code, None
        raise PublishError(f"GitHub API {method} {path} failed: HTTP {code} — {body}") from None
    except urllib.error.URLError as exc:
        raise PublishError(f"GitHub API request failed: {exc.reason}") from exc


def deploy_to_github(
    dist_dir: Path,
    repo: str,
    branch: str,
    token: str,
    message: str = "Publish site (amazon-zero-capital-agent)",
    timeout: int = 60,
) -> dict:
    """Atomically replace the branch tree with dist_dir and return commit + URL info."""
    dist_dir = Path(dist_dir)
    if "/" not in repo:
        raise PublishError("repo must look like 'owner/name'")
    owner, name = repo.split("/", 1)
    if not token:
        raise PublishError("GitHub token is empty — set GITHUB_TOKEN (or the env var named in config.github_token_env)")

    _, info = _request("GET", f"/repos/{repo}", token, timeout=timeout)
    default_branch = info.get("default_branch", "main")

    status, ref = _request("GET", f"/repos/{repo}/git/ref/heads/{branch}", token, timeout=timeout, allow_404=True)
    branch_exists = status == 200 and ref is not None
    parent_commit = None
    if branch_exists:
        parent_commit = ref["object"]["sha"]
    elif branch != default_branch:
        d_status, d_ref = _request("GET", f"/repos/{repo}/git/ref/heads/{default_branch}", token, timeout=timeout, allow_404=True)
        if d_status == 200 and d_ref is not None:
            parent_commit = d_ref["object"]["sha"]

    files = sorted(p for p in dist_dir.rglob("*") if p.is_file())
    if not files:
        raise PublishError(f"Nothing to publish: {dist_dir} is empty (run `site build` first)")

    entries = []
    for path in files:
        rel = path.relative_to(dist_dir).as_posix()
        blob = _request(
            "POST", f"/repos/{repo}/git/blobs", token,
            {"content": base64.b64encode(path.read_bytes()).decode("ascii"), "encoding": "base64"},
            timeout=timeout,
        )[1]
        entries.append({"path": rel, "mode": "100644", "type": "blob", "sha": blob["sha"]})

    tree_payload: dict = {"tree": entries}
    tree = _request("POST", f"/repos/{repo}/git/trees", token, tree_payload, timeout=timeout)[1]
    commit_payload: dict = {"message": message, "tree": tree["sha"]}
    if parent_commit:
        commit_payload["parents"] = [parent_commit]
    commit = _request("POST", f"/repos/{repo}/git/commits", token, commit_payload, timeout=timeout)[1]

    if branch_exists:
        _request("PATCH", f"/repos/{repo}/git/refs/heads/{branch}", token, {"sha": commit["sha"], "force": True}, timeout=timeout)
    else:
        _request("POST", f"/repos/{repo}/git/refs", token, {"ref": f"refs/heads/{branch}", "sha": commit["sha"]}, timeout=timeout)

    pages_status, _ = _request("GET", f"/repos/{repo}/pages", token, timeout=timeout, allow_404=True)
    pages_note = "already enabled"
    if pages_status == 404:
        try:
            _request("POST", f"/repos/{repo}/pages", token, {"source": {"branch": branch, "path": "/"}}, timeout=timeout)
            pages_note = "enabled now (branch root)"
        except PublishError as exc:
            pages_note = f"could not enable automatically — enable Settings → Pages manually ({exc})"

    if name.lower() == f"{owner.lower()}.github.io":
        url = f"https://{owner}.github.io/"
    else:
        url = f"https://{owner}.github.io/{name}/"
    return {"commit": commit["sha"], "files": len(entries), "url": url, "pages": pages_note, "branch": branch}
