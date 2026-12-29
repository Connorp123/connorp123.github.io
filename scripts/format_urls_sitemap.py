import datetime
import os
import re
import subprocess

SITE = "https://connorpeace.com"


# Must be run from repository root, not from within scripts folder
def process_sitemap():
    """
    Process every page listed in sitemap.xml
    """
    root_directory = os.getcwd()  # Repository root
    file_path = os.path.join(root_directory, "sitemap.xml")
    process_file(file_path)


def process_file(file_path):
    """
    For each <url> in the file:
    1. Format its address the way GitHub Pages serves it: no ".html", and a final slash only for folders.
    2. Set <lastmod> to the day its page last changed.
    """
    with open(file_path, 'r', encoding='utf-8') as file:
        content = file.read()

    content = re.sub(r'<url>.*?</url>', lambda match: process_url(match.group(0)), content, flags=re.DOTALL)

    with open(file_path, 'w', encoding='utf-8') as file:
        file.write(content)
    print(f"Processed: {file_path}")


def process_url(url):
    location = re.search(r'<loc>(.+?)</loc>', url).group(1)
    path = re.sub(r'(\.html)?/?$', '', location.removeprefix(SITE)).lstrip("/")

    if not path:
        location, page = SITE, "index.html"
    elif os.path.isfile(f"{path}/index.html"):
        location, page = f"{SITE}/{path}/", f"{path}/index.html"
    else:
        location, page = f"{SITE}/{path}", f"{path}.html"

    return f"""<url>
        <loc>{location}</loc>
        <lastmod>{get_last_modified(page)}</lastmod>
    </url>"""


def get_last_modified(page):
    if not os.path.isfile(page):
        raise FileNotFoundError(f"sitemap.xml lists {page}, which doesn't exist")

    # An edit that isn't committed yet, such as one from an earlier step of the workflow
    if run_git("status", "--porcelain", "--", page):
        return datetime.datetime.now(datetime.timezone.utc).date().isoformat()

    return run_git("log", "-1", "--format=%cs", "--", page)


def run_git(*arguments):
    return subprocess.run(["git", *arguments], capture_output=True, text=True, check=True).stdout.strip()


if __name__ == "__main__":
    process_sitemap()
