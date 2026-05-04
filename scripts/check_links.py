import os
import re
import sys
import time
import urllib.error
import urllib.request


URL_RE = re.compile(r"https?://[^\s)>\"]+")
LOGIN_RE = re.compile(
    r"(you(?:’|')re almost there|sign in|log in|sso|bytedance sso)",
    re.IGNORECASE,
)


def iter_entry_files(root: str):
    entries_dir = os.path.join(root, "entries")
    if not os.path.isdir(entries_dir):
        return
    for entry_id in sorted(os.listdir(entries_dir)):
        p = os.path.join(entries_dir, entry_id, "design.md")
        if os.path.isfile(p):
            yield p
    design_md_dir = os.path.join(root, "design-md")
    if not os.path.isdir(design_md_dir):
        return
    for entry_id in sorted(os.listdir(design_md_dir)):
        p = os.path.join(design_md_dir, entry_id, "DESIGN.md")
        if os.path.isfile(p):
            yield p


def extract_urls(text: str):
    urls = []
    for u in URL_RE.findall(text):
        u = u.rstrip(".,;]")
        urls.append(u)
    return urls


def request_url(url: str, timeout_s: float):
    headers = {"User-Agent": "design-md-link-check/1.0"}
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=timeout_s) as resp:
                status = getattr(resp, "status", 200)
                final_url = getattr(resp, "url", url)
                snippet = ""
                if method == "GET":
                    raw = resp.read(2048)
                    snippet = raw.decode("utf-8", errors="ignore")
                return status, final_url, snippet
        except urllib.error.HTTPError as e:
            if method == "HEAD" and e.code in (405, 501):
                continue
            return e.code, url, ""
        except Exception:
            return None, url, ""
    return None, url, ""


def main():
    root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    timeout_s = float(os.environ.get("LINK_CHECK_TIMEOUT_S", "12"))
    sleep_s = float(os.environ.get("LINK_CHECK_SLEEP_S", "0.2"))

    urls = set()
    for fp in iter_entry_files(root):
        with open(fp, "r", encoding="utf-8") as f:
            urls.update(extract_urls(f.read()))

    urls = sorted(urls)
    failures = []

    for url in urls:
        status, final_url, snippet = request_url(url, timeout_s=timeout_s)
        ok = status is not None and 200 <= status < 400 and not LOGIN_RE.search(snippet)
        if not ok:
            failures.append((url, status, final_url))
        time.sleep(sleep_s)

    if failures:
        for url, status, final_url in failures:
            print(f"FAIL {status} {url} -> {final_url}")
        return 1

    print(f"OK {len(urls)} urls")
    return 0


if __name__ == "__main__":
    sys.exit(main())
