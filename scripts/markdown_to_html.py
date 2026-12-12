"""Small, dependency-free Markdown renderer for the released full-text manuscript."""
from __future__ import annotations

import html
import re


_HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
_LIST_RE = re.compile(r"^(\s*)([-+*]|\d+[.)])\s+(.*)$")
_URL_RE = re.compile(r"https?://[^\s<]+")
_INLINE_TOKEN_RE = re.compile(
    r"(\x60[^\x60]+\x60|\\\([^\n]*?\\\)|\[[^\]]+\]\([^)]+\)|"
    r"\*\*.+?\*\*|~~.+?~~|(?<!\*)\*[^*\n]+\*(?!\*))"
)
_FENCE = chr(96) * 3
_INLINE_TEX_CODE = re.compile(r"`([^`\n]*\\[A-Za-z]+[^`\n]*)`")


def normalize_full_text_markdown(markdown: str) -> str:
    """Prepare a stable Markdown input for HTML, PDF, and LaTeX rendering.

    Insert blank lines before ATX headings so Pandoc cannot absorb a heading
    into the preceding paragraph when an editorial source omits the separator.
    Convert inline TeX stored in code spans to math delimiters without changing
    the registered editorial source file.
    """
    separated = re.sub(r"(?m)(?<!\n)\n(?=#{1,6}\s)", "\n\n", markdown)
    return _INLINE_TEX_CODE.sub(
        lambda match: r"\(" + match.group(1) + r"\)",
        separated,
    )

def _slugify(value: str) -> str:
    value = re.sub(r"\x60([^\x60]*)\x60", r"\1", value)
    value = re.sub(r"\[(.*?)\]\(.*?\)", r"\1", value)
    value = re.sub(r"[*_~]", "", value)
    value = re.sub(r"[^a-zA-Z0-9]+", "-", value.casefold()).strip("-")
    return value or "section"


def _render_plain(value: str) -> str:
    output = []
    position = 0
    for match in _URL_RE.finditer(value):
        raw_url = match.group(0)
        url = raw_url.rstrip(".,;:!?")
        output.append(html.escape(value[position:match.start()]))
        escaped_url = html.escape(url, quote=True)
        output.append(
            f'<a href="{escaped_url}" target="_blank" rel="noopener noreferrer">'
            f"{html.escape(url)}</a>"
        )
        output.append(html.escape(raw_url[len(url):]))
        position = match.end()
    output.append(html.escape(value[position:]))
    return "".join(output)


def render_inline(value: str) -> str:
    output = []
    position = 0
    for match in _INLINE_TOKEN_RE.finditer(value):
        output.append(_render_plain(value[position:match.start()]))
        token = match.group(0)
        if token.startswith(chr(96)):
            output.append(f"<code>{html.escape(token[1:-1])}</code>")
        elif token.startswith(r"\("):
            equation = token[2:-2]
            output.append(
                '<span class="math inline">' + r"\(" +
                html.escape(equation, quote=False) + r"\)" + "</span>"
            )
        elif token.startswith("["):
            link_match = re.fullmatch(r"\[([^\]]+)\]\(([^)]+)\)", token)
            if link_match:
                label, target = link_match.groups()
                safe_target = target.strip()
                if safe_target.startswith(("https://", "http://", "#", "/")):
                    attrs = f'href="{html.escape(safe_target, quote=True)}"'
                    if safe_target.startswith(("https://", "http://")):
                        attrs += ' target="_blank" rel="noopener noreferrer"'
                    output.append(f"<a {attrs}>{render_inline(label)}</a>")
                else:
                    output.append(html.escape(token))
            else:
                output.append(html.escape(token))
        elif token.startswith("**"):
            output.append(f"<strong>{render_inline(token[2:-2])}</strong>")
        elif token.startswith("~~"):
            output.append(f"<del>{render_inline(token[2:-2])}</del>")
        else:
            output.append(f"<em>{render_inline(token[1:-1])}</em>")
        position = match.end()
    output.append(_render_plain(value[position:]))
    return "".join(output)


def _split_table_row(line: str) -> list[str]:
    value = line.strip()
    if value.startswith("|"):
        value = value[1:]
    if value.endswith("|"):
        value = value[:-1]
    return [cell.replace(r"\|", "|").strip() for cell in re.split(r"(?<!\\)\|", value)]


def _is_table(lines: list[str], index: int) -> bool:
    if index + 1 >= len(lines) or "|" not in lines[index]:
        return False
    separator = _split_table_row(lines[index + 1])
    return bool(separator) and all(
        re.fullmatch(r":?-{3,}:?", cell.strip()) for cell in separator
    )


def _is_block_start(lines: list[str], index: int) -> bool:
    line = lines[index]
    stripped = line.strip()
    return bool(
        _HEADING_RE.match(line)
        or re.fullmatch(r"([-*_])\s*\1\s*\1(?:\s*\1)*", stripped)
        or stripped.startswith((">", r"\[", "$$", _FENCE))
        or _LIST_RE.match(line)
        or _is_table(lines, index)
    )


def render_markdown_document(markdown: str) -> tuple[str, str]:
    """Return rendered article HTML and a compact table of contents."""
    lines = markdown.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    output: list[str] = []
    headings: list[tuple[int, str, str]] = []
    used_ids: set[str] = set()
    saw_title = False
    subtitle_skipped = False
    index = 0

    while index < len(lines):
        line = lines[index]
        stripped = line.strip()

        if not stripped:
            index += 1
            continue

        heading = _HEADING_RE.match(line)
        if heading:
            level = len(heading.group(1))
            title = heading.group(2).strip()
            anchor = _slugify(title)
            base = anchor
            suffix = 2
            while anchor in used_ids:
                anchor = f"{base}-{suffix}"
                suffix += 1
            used_ids.add(anchor)
            output.append(f'<h{level} id="{anchor}">{render_inline(title)}</h{level}>')
            if level == 1:
                saw_title = True
            elif level == 2 and saw_title and not subtitle_skipped:
                subtitle_skipped = True
            elif level in (2, 3):
                headings.append((level, title, anchor))
            index += 1
            continue

        if re.fullmatch(r"([-*_])\s*\1\s*\1(?:\s*\1)*", stripped):
            output.append("<hr>")
            index += 1
            continue

        if stripped in (r"\[", "$$"):
            closing = r"\]" if stripped == r"\[" else "$$"
            index += 1
            equation_lines = []
            while index < len(lines) and lines[index].strip() != closing:
                equation_lines.append(lines[index])
                index += 1
            if index >= len(lines):
                raise ValueError("Unclosed display-math block in full-text manuscript.")
            equation = "\n".join(equation_lines).strip()
            output.append(
                '<div class="math display full-text-equation">' +
                r"\[" + html.escape(equation, quote=False) + r"\]" + "</div>"
            )
            index += 1
            continue

        if stripped.startswith(_FENCE):
            language = stripped[len(_FENCE):].strip()
            code_lines = []
            index += 1
            while index < len(lines) and not lines[index].strip().startswith(_FENCE):
                code_lines.append(lines[index])
                index += 1
            if index >= len(lines):
                raise ValueError("Unclosed fenced code block in full-text manuscript.")
            class_attr = (
                f' class="language-{html.escape(language, quote=True)}"'
                if language else ""
            )
            output.append(
                "<pre><code" + class_attr + ">" +
                html.escape("\n".join(code_lines)) + "</code></pre>"
            )
            index += 1
            continue

        if stripped.startswith(">"):
            quote_lines = []
            while index < len(lines) and lines[index].strip().startswith(">"):
                quote_lines.append(re.sub(r"^\s*>\s?", "", lines[index]))
                index += 1
            output.append(
                "<blockquote><p>" + render_inline(" ".join(quote_lines)) +
                "</p></blockquote>"
            )
            continue

        if _is_table(lines, index):
            headers = _split_table_row(lines[index])
            index += 2
            rows = []
            while index < len(lines) and lines[index].strip() and "|" in lines[index]:
                rows.append(_split_table_row(lines[index]))
                index += 1
            head_html = "".join(
                f'<th scope="col">{render_inline(cell)}</th>' for cell in headers
            )
            row_html = []
            for row in rows:
                cells = "".join(f"<td>{render_inline(cell)}</td>" for cell in row)
                row_html.append("<tr>" + cells + "</tr>")
            output.append(
                '<div class="table-wrap full-text-table-wrap"><table class="full-text-table">'
                f"<thead><tr>{head_html}</tr></thead><tbody>{''.join(row_html)}</tbody>"
                "</table></div>"
            )
            continue

        list_match = _LIST_RE.match(line)
        if list_match:
            ordered = bool(re.fullmatch(r"\d+[.)]", list_match.group(2)))
            list_tag = "ol" if ordered else "ul"
            base_indent = len(list_match.group(1))
            items = []
            while index < len(lines):
                current = _LIST_RE.match(lines[index])
                if not current or len(current.group(1)) != base_indent:
                    break
                current_ordered = bool(re.fullmatch(r"\d+[.)]", current.group(2)))
                if current_ordered != ordered:
                    break
                items.append("<li>" + render_inline(current.group(3).strip()) + "</li>")
                index += 1
            output.append(f"<{list_tag}>" + "".join(items) + f"</{list_tag}>")
            continue

        paragraph_lines = []
        while index < len(lines) and lines[index].strip():
            if _is_block_start(lines, index):
                break
            paragraph_lines.append(lines[index].rstrip())
            index += 1
        if paragraph_lines:
            paragraph = " ".join(part.strip() for part in paragraph_lines)
            output.append("<p>" + render_inline(paragraph) + "</p>")
        else:
            output.append("<p>" + render_inline(stripped) + "</p>")
            index += 1

    toc_items = []
    for level, title, anchor in headings:
        toc_items.append(
            f'<li class="toc-level-{level}"><a href="#{html.escape(anchor, quote=True)}">'
            f"{render_inline(title)}</a></li>"
        )
    toc = (
        '<nav class="full-text-toc" aria-label="Full-text contents">'
        "<details open><summary>Contents</summary><ol>"
        + "".join(toc_items)
        + "</ol></details></nav>"
    )
    return "\n".join(output), toc
