"""Static DOM structure of a generated page (ids + nearest id'd ancestor), from the HTML source only.

Used by the static analyzers (M1 generic instantiation, M4 DOM summary). No browser involved.
"""
import json, os
from html.parser import HTMLParser

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class _P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack = []  # (tag, id or None)
        self.elems = []  # dict(id, tag, parent_id, depth, classes)
        self.text_of = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        eid = a.get("id")
        if eid:
            parent = next((i for t, i in reversed(self.stack) if i), None)
            self.elems.append({"id": eid, "tag": tag, "parent_id": parent,
                               "class": a.get("class", ""), "depth": len(self.stack)})
            self.text_of[eid] = ""
        if tag not in VOID:
            self.stack.append((tag, eid))

    def handle_endtag(self, tag):
        for k in range(len(self.stack) - 1, -1, -1):
            if self.stack[k][0] == tag:
                del self.stack[k:]
                break

    def handle_data(self, data):
        d = " ".join(data.split())
        if not d:
            return
        for t, i in self.stack:
            if i and len(self.text_of[i]) < 60:
                self.text_of[i] = (self.text_of[i] + " " + d).strip()[:60]


def structure(html):
    p = _P()
    p.feed(html)
    for e in p.elems:
        e["text"] = p.text_of.get(e["id"], "")
    return p.elems


def page_structure(page_id):
    return structure(open(os.path.join(ROOT, "data", "pages", page_id, "page.html")).read())


if __name__ == "__main__":
    import sys
    print(json.dumps(page_structure(sys.argv[1]), indent=1))
