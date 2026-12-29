import os
import re


# Must be run from repository root, not from within scripts folder
def build_gallery():
    """
    Write the links between gallery pages into the HTML, so crawlers can follow them without running JavaScript.

    gallery-pages.js sets which sketches are in the gallery and their order. Each link uses the <h1> of the page it
    goes to. To add a sketch:
    1. Add its page to art/ and its name to gallery-pages.js.
    2. Optionally, add a 1200x630 image at static/img/thumbnails/<name>.jpg.
    """
    pages = read_gallery_pages()
    titles = {page: read_h1(page) for page in pages}

    for index, page in enumerate(pages):
        previous_page = pages[index - 1] if index > 0 else None
        next_page = pages[index + 1] if index + 1 < len(pages) else None
        write_controls(page, previous_page, next_page, titles)

    write_index(pages, titles)


def read_gallery_pages():
    content = read_file("gallery-pages.js")
    content = re.sub(r"//.*", "", content)
    return re.findall(r'"([^"]+)"', content)


def read_h1(page):
    match = re.search(r"<h1>(.*?)</h1>", read_file(page_path(page)), re.DOTALL)
    if not match:
        raise ValueError(f"{page_path(page)} has no <h1>, so there is no name to link to it with")
    return " ".join(match.group(1).split())


def write_controls(page, previous_page, next_page, titles):
    links = []
    if previous_page:
        links.append(f'<a id="back" href="./{previous_page}" rel="prev">&larr;&nbsp;{titles[previous_page]}</a>')
    if next_page:
        links.append(f'<a id="forward" href="./{next_page}" rel="next">{titles[next_page]}&nbsp;&rarr;</a>')

    replace_block(page_path(page), '<div class="controls">', "</div>", links, indent=8)


def write_index(pages, titles):
    items = []
    for index, page in enumerate(pages):
        items.append("<li>")
        items.append(f'    <a href="./{page}">')
        if os.path.isfile(f"static/img/thumbnails/{page}.jpg"):
            # Images below the first rows load when they're scrolled to
            lazy = ' loading="lazy"' if index >= 6 else ""
            items.append(f'        <img src="../static/img/thumbnails/{page}.jpg" alt="" width="1200" height="630"{lazy}>')
        else:
            print(f"No thumbnail for {page}")
        items.append(f"        <span>{titles[page]}</span>")
        items.append("    </a>")
        items.append("</li>")

    replace_block("art/index.html", '<ul class="sketches">', "</ul>", items, indent=12)


def replace_block(file_path, start_tag, end_tag, lines, indent):
    """
    Replace everything between start_tag and the end_tag that follows it.
    """
    content = read_file(file_path)
    pattern = re.compile(f"({re.escape(start_tag)}\n).*?([ \t]*{re.escape(end_tag)})", re.DOTALL)
    if not pattern.search(content):
        raise ValueError(f"{file_path} has no {start_tag} block")
    body = "".join(f"{' ' * indent}{line}\n" for line in lines)
    content = pattern.sub(lambda match: match.group(1) + body + match.group(2), content, count=1)

    with open(file_path, 'w', encoding='utf-8') as file:
        file.write(content)
    print(f"Processed: {file_path}")


def page_path(page):
    return f"art/{page}.html"


def read_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()


if __name__ == "__main__":
    build_gallery()
