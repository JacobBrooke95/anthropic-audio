"""Working papers: turn the Markdown edition of an Anthropic Institute paper into Post blocks.

Each working paper has a landing page (abstract) and a PDF; many also get a Markdown edition
with LaTeX math and written-out figure notes. That Markdown is what a full reading is built
from: prose is read as written, inline math is put into spoken words, footnotes are gathered
at the end, and the reference list and appendices are left to the paper itself.

Blocks carry two forms, like everywhere else in the pipeline: "text" is what the voice reads,
"html" is what the episode page shows (math stays as LaTeX there).
"""
from __future__ import annotations
import re, html as H

# ----------------------------------------------------------------------------- LaTeX -> speech

GREEK = {
    "alpha": "alpha", "beta": "beta", "gamma": "gamma", "delta": "delta", "epsilon": "epsilon",
    "varepsilon": "epsilon", "zeta": "zeta", "eta": "eta", "theta": "theta", "vartheta": "theta",
    "iota": "iota", "kappa": "kappa", "lambda": "lambda", "mu": "mu", "nu": "nu", "xi": "xi",
    "pi": "pi", "varpi": "pi", "rho": "rho", "varrho": "rho", "sigma": "sigma", "varsigma": "sigma",
    "tau": "tau", "upsilon": "upsilon", "phi": "phi", "varphi": "phi", "chi": "chi", "psi": "psi",
    "omega": "omega", "Gamma": "capital gamma", "Theta": "capital theta", "Lambda": "capital lambda",
    "Xi": "capital xi", "Pi": "capital pi", "Sigma": "capital sigma", "Phi": "capital phi",
    "Psi": "capital psi", "Omega": "capital omega", "ell": "l",
}
PREFIX = {"Delta": "delta", "partial": "partial", "nabla": "del"}       # operators that bind to what follows
FUNCS = {"ln": "log", "log": "log", "exp": "exp", "max": "the maximum of", "min": "the minimum of", "sup": "sup", "inf": "inf",
         "lim": "the limit", "Pr": "the probability", "arg": "arg", "sin": "sine", "cos": "cosine",
         "tan": "tangent", "det": "the determinant", "Var": "the variance", "Cov": "the covariance"}
BIGOPS = {"sum": "the sum", "prod": "the product", "int": "the integral"}
OPS = {
    "=": "equals", "+": "plus", "-": "minus", "−": "minus", "/": "over", "<": "is less than", ">": "is greater than",
    "times": "times", "cdot": "times", "ast": "times", "div": "divided by", "pm": "plus or minus",
    "approx": "is approximately", "simeq": "is approximately", "sim": "is distributed as", "equiv": "is defined as",
    "le": "is at most", "leq": "is at most", "ge": "is at least", "geq": "is at least", "neq": "is not equal to",
    "ne": "is not equal to", "ll": "is much less than", "gg": "is much greater than", "propto": "is proportional to",
    "in": "in", "to": "goes to", "rightarrow": "goes to", "Rightarrow": "implies", "mapsto": "maps to",
    "mid": "given", "|": "given", "cup": "union", "cap": "intersect", "wedge": "and", "vee": "or",
    "leftarrow": "comes from", "iff": "if and only if",
}
WORDS = {"infty": "infinity", "ldots": "and so on", "dots": "and so on", "cdots": "and so on", "prime": "prime",
         "%": "percent", "$": "dollars", "&": "and", "#": "number", "forall": "for all", "exists": "there exists",
         "emptyset": "the empty set", "top": "transpose", "circ": "composed with", "star": "star"}
ACCENTS = {"bar": "bar", "overline": "bar", "hat": "hat", "widehat": "hat", "tilde": "tilde", "widetilde": "tilde",
           "dot": "dot", "ddot": "double dot", "vec": "vector", "underline": "underline", "check": "check"}
TEXTISH = ("text", "mathrm", "textit", "mathit", "operatorname", "textbf", "mathbf", "mathsf", "textrm",
           "mathbb", "mathcal", "boldsymbol", "bm", "mathscr", "textsc", "texttt", "mbox", "emph")
SKIP = {"left", "right", "big", "Big", "bigg", "Bigg", "bigl", "bigr", "Bigl", "Bigr", "biggl", "biggr",
        "displaystyle", "textstyle", "scriptstyle", "limits", "nolimits", "quad", "qquad", ",", ";", "!", ":",
        " ", "nonumber", "notag", "hfill", "smash", "phantom", "middle", "kern", "tfrac_", "strut"}
SKIP_WITH_ARG = {"tag", "label", "begin", "end", "hspace", "vspace", "color", "phantom", "vphantom", "hphantom"}

_TOK = re.compile(
    r"\\(?:%s)\s*\{[^{}]*\}" % "|".join(TEXTISH[:11])      # \text{...} and friends, kept whole
    + r"|\\[A-Za-z]+|\\.|[{}^_]|\d+(?:[.,]\d+)*|[A-Za-z]|\S"
)


def _tree(tokens: list[str]) -> list:
    """Nest {...} groups."""
    root: list = []
    stack = [root]
    for t in tokens:
        if t == "{":
            g: list = []
            stack[-1].append(g); stack.append(g)
        elif t == "}":
            if len(stack) > 1:
                stack.pop()
        else:
            stack[-1].append(t)
    return root


def _plain(node) -> str:
    """Raw text of a node, for labels."""
    if isinstance(node, list):
        return "".join(_plain(n) for n in node)
    m = re.match(r"\\[A-Za-z]+\s*\{([^{}]*)\}$", node)
    if m:
        return m.group(1)
    return node


class _Say:
    """Render a token tree as a list of items: (kind, words, scripted)."""

    def __init__(self):
        self.items: list[list] = []      # [kind, words, scripted]

    def emit(self, kind: str, words: str, scripted: bool = False):
        words = words.strip()
        if words:
            self.items.append([kind, words, scripted])

    def run(self, nodes: list) -> str:
        i, n = 0, len(nodes)

        def arg():
            nonlocal i
            i += 1
            return nodes[i] if i < n else []

        while i < n:
            t = nodes[i]
            if isinstance(t, list):
                inner = say(t)
                self.emit("group" if " " in inner else "var", inner)
            elif t in ("^", "_"):
                a = arg()
                self._script(t, a)
            elif t.startswith("\\") and len(t) > 1:
                name = t[1:]
                m = re.match(r"([A-Za-z]+)\s*\{([^{}]*)\}$", name)
                if m:                                        # \text{...}
                    self.emit("text", re.sub(r"\s+", " ", m.group(2)).replace("~", " "))
                elif name in GREEK:
                    self.emit("greek", GREEK[name])
                elif name in PREFIX:
                    self.emit("prefix", PREFIX[name])
                elif name in FUNCS:
                    self.emit("func", FUNCS[name])
                elif name in BIGOPS:
                    self.emit("bigop", BIGOPS[name])
                elif name in OPS:
                    self.emit("op", OPS[name])
                elif name in WORDS:
                    self.emit("word", WORDS[name])
                elif name in ("frac", "tfrac", "dfrac"):
                    a, b = say(_aslist(arg())), say(_aslist(arg()))
                    self.emit("group", f"{a} over {b}" if " " not in a + b else f"{a}, over {b},")
                elif name == "sqrt":
                    self.emit("group", f"the square root of {say(_aslist(arg()))},")
                elif name in ACCENTS:
                    self.emit("var", f"{say(_aslist(arg()))} {ACCENTS[name]}", True)
                elif name in TEXTISH:
                    a = arg()
                    self.emit("text" if name in ("text", "mbox", "textrm", "texttt", "textsc", "emph") else "var",
                              _plain(a) if name in ("text", "mbox", "textrm", "texttt") else say(_aslist(a)))
                elif name in SKIP_WITH_ARG:
                    arg()
                elif name in SKIP:
                    pass
                elif name == "\\":
                    self.emit("punct", ",")
                elif name in ("{", "}"):
                    pass
                elif len(name) == 1:                         # escaped symbol
                    self.emit("word", WORDS.get(name, ""))
                else:
                    self.emit("word", name)                  # unknown command: say its name
            elif re.match(r"\d", t):
                self.emit("num", t)
            elif re.match(r"[A-Za-z]$", t):
                self.emit("var", t)
            elif t in OPS:
                self.emit("op", OPS[t])
            elif t in "([":
                j, depth = i + 1, 1
                while j < n and depth:
                    if nodes[j] in ("(", "["):
                        depth += 1
                    elif nodes[j] in (")", "]"):
                        depth -= 1
                    j += 1
                inner_nodes = nodes[i + 1:j - 1] if depth == 0 else nodes[i + 1:]
                sub = _Say()
                inner = sub.run(inner_nodes)
                has_op = any(k == "op" for k, _, _ in sub.items)
                self.items.append(["paren", inner, has_op])
                i = j - 1 if depth == 0 else n
            elif t in ")]":
                pass
            elif t == "'":
                self._attach("prime")
            elif t in ",;:":
                self.emit("punct", ",")
            elif t == ".":
                self.emit("punct", ".")
            elif t == "*":
                self.emit("word", "star")
            elif t == "%":
                self.emit("word", "percent")
            elif t in "&~":
                pass
            elif t == "!":
                self._attach("factorial")
            else:
                self.emit("word", t)
            i += 1
        return self.join()

    def _attach(self, words: str):
        if self.items and self.items[-1][0] in ("var", "greek", "group", "paren", "num", "bigop", "func", "text", "prefix"):
            self.items[-1][1] += " " + words
            self.items[-1][2] = True if self.items[-1][0] != "paren" else self.items[-1][2]
        else:
            self.emit("word", words)

    def _script(self, kind: str, a):
        raw = _plain(a).strip()
        words = say(_aslist(a))
        base = self.items[-1][0] if self.items else None
        if kind == "_":
            w = words.replace(",", "")
            if base == "bigop":
                self.items[-1][1] += (" from " + w) if " equals " in f" {w} " else (" over " + w)
            else:
                self._attach(w)
            return
        if base == "bigop":
            self._attach("to " + words)
        elif raw == "2":
            self._attach("squared")
        elif raw == "3":
            self._attach("cubed")
        elif raw in ("*", "\\ast", "\\star"):
            self._attach("star")
        elif raw in ("\\prime", "'"):
            self._attach("prime")
        elif raw == "-1":
            self._attach("inverse")
        elif raw in ("T", "\\top", "\\intercal") and base in ("paren", "group"):
            self._attach("transpose")
        elif re.match(r"(?:[A-Z][A-Za-z]{0,11}|\\(?:text|mathrm|mathit|textit)\s*\{[^{}]*\})$", raw):
            self._attach(words)                              # a label such as theta^H
        else:
            self._attach("to the power " + words + ",")

    def join(self) -> str:
        out: list[str] = []
        prev = None
        for it in self.items:
            kind, words, flag = it
            if kind == "paren":
                lead = ""
                if prev and prev[0] in ("var", "greek", "group", "paren", "num"):
                    plain_letter = prev[0] == "var" and not prev[2] and len(prev[1]) == 1
                    if plain_letter and (prev[1].isupper() or not flag):
                        lead = "of"
                    elif prev[0] != "num" or flag:
                        lead = "times"
                elif prev and prev[0] in ("func", "bigop", "prefix"):
                    lead = "of"
                body = f"the quantity {words}," if flag else f"{words},"
                if lead == "of" and not flag:
                    body = f"{words},"
                out.append((lead + " " + body).strip())
            else:
                if prev and kind in ("var", "greek", "group", "func", "bigop", "prefix") and prev[0] in ("var", "greek", "group", "paren"):
                    both_plain = (kind == "var" and prev[0] == "var" and not flag and not prev[2]
                                  and len(words) == 1 and len(prev[1]) == 1)
                    if not both_plain:
                        out.append("times")
                if kind == "bigop":
                    words += " of"
                out.append(words)
            prev = it
        s = " ".join(out)
        s = re.sub(r"\s+([,.])", r"\1", s)
        s = re.sub(r",(\s*,)+", ",", s)
        s = re.sub(r",\s*\.", ".", s)
        s = re.sub(r"\b(equals|plus|minus|times|over|than|most|least|approximately|as|of),", r"\1", s)
        return re.sub(r"\s+", " ", s).strip(" ,")


def _aslist(node) -> list:
    return node if isinstance(node, list) else [node]


def say(nodes: list) -> str:
    return _Say().run(nodes)


def tex_speech(tex: str) -> str:
    """Spoken form of a LaTeX math fragment, e.g. '\\Delta \\ln Y_t' -> 'delta log Y t'."""
    tex = tex.replace("\\!", "").replace("\\,", " ").replace("\\;", " ").replace("\\:", " ")
    return say(_tree(_TOK.findall(tex)))


def equation_speech(tex: str, max_chars: int = 240) -> tuple[str, str | None]:
    """(spoken sentence, equation number or None) for a display equation."""
    m = re.search(r"\\tag\{([^{}]*)\}", tex)
    tag = m.group(1) if m else None
    spoken = tex_speech(tex).rstrip(".,")
    name = f"Equation {tag}" if tag else "An equation"
    if not spoken or len(spoken) > max_chars or "\\begin{" in tex and len(spoken) > max_chars // 2:
        return (f"{name} appears here in the paper." if tag else "An equation appears here in the paper."), tag
    return (f"Equation {tag}. {spoken}." if tag else f"{spoken[0].upper()}{spoken[1:]}."), tag


# ----------------------------------------------------------------------------- inline Markdown

_INLINE = re.compile(
    r"(?P<math>(?<![\\$])\$(?!\$)(?P<tex>(?:\\.|[^$\\])+?)\$)"
    r"|(?P<fn>\[\^(?P<fnid>[^\]\s]+)\])"
    r"|(?P<link>\[(?P<ltext>[^\]]+)\]\((?P<href>[^)\s]+)\))"
    r"|(?P<bold>\*\*(?P<btext>.+?)\*\*)"
    r"|(?P<ital>(?<![\w*])\*(?P<itext>[^*\s](?:[^*]*[^*\s])?)\*(?!\w))"
    r"|(?P<code>`(?P<ctext>[^`]+)`)"
    r"|(?P<esc>\\(?P<echar>[$%&#_*\[\]<>~|]))"
)


def inline(s: str, base: str, links: list[dict], notes: list[str] | None = None) -> tuple[str, str]:
    """(spoken text, html) for one run of Markdown inline content."""
    from urllib.parse import urljoin
    text, html_, pos = [], [], 0
    for m in _INLINE.finditer(s):
        plain = s[pos:m.start()]
        text.append(plain); html_.append(H.escape(plain, quote=False))
        pos = m.end()
        if m.group("math"):
            tex = m.group("tex").strip()
            text.append(" " + tex_speech(tex) + " ")
            html_.append(f"<code>{H.escape(tex, quote=False)}</code>")
        elif m.group("fn"):
            fid = m.group("fnid")
            if notes is not None and fid not in notes:
                notes.append(fid)
            if fid != "*":
                html_.append(f"<sup>{H.escape(fid)}</sup>")
        elif m.group("link"):
            t, h = inline(m.group("ltext"), base, links, notes)
            href = urljoin(base, m.group("href"))
            if t.strip() and not any(l["href"] == href for l in links) and not href.startswith("#"):
                links.append({"text": t.strip(), "href": href})
            text.append(t); html_.append(f'<a href="{H.escape(href)}">{h}</a>')
        elif m.group("bold"):
            t, h = inline(m.group("btext"), base, links, notes)
            text.append(t); html_.append(f"<strong>{h}</strong>")
        elif m.group("ital"):
            t, h = inline(m.group("itext"), base, links, notes)
            text.append(t); html_.append(f"<em>{h}</em>")
        elif m.group("code"):
            text.append(m.group("ctext")); html_.append(f"<code>{H.escape(m.group('ctext'), quote=False)}</code>")
        elif m.group("esc"):
            text.append(m.group("echar")); html_.append(H.escape(m.group("echar"), quote=False))
    rest = s[pos:]
    text.append(rest); html_.append(H.escape(rest, quote=False))
    t = re.sub(r"\s+", " ", "".join(text)).strip()
    t = re.sub(r"\s+([,.;:!?)])", r"\1", t)
    t = re.sub(r"([(])\s+", r"\1", t)
    return t, re.sub(r"\s+", " ", "".join(html_)).strip()


# ----------------------------------------------------------------------------- block parser

_HEAD = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
_ITEM = re.compile(r"^(\s*)(?:[-*+]|(\d+)[.)])\s+(.*)$")
_FNDEF = re.compile(r"^\[\^([^\]\s]+)\]:\s*(.*)$")
_BACK = re.compile(r"^(references|bibliography|works cited|appendix\b|appendices\b|online appendix|"
                   r"supplementary\b|supplemental\b)", re.I)
MAX_TABLE_CELLS = 40


def _strip_comments(md: str) -> str:
    md = re.sub(r"(?m)^[ \t>]*<!--.*?-->[ \t]*\n", "", md)       # page markers on their own line
    return re.sub(r"<!--.*?-->", "", md, flags=re.S)


def _front_matter(md: str) -> tuple[dict, str]:
    m = re.match(r"\A---\s*\n(.*?)\n---\s*\n", md, re.S)
    if not m:
        return {}, md
    meta = {}
    for line in m.group(1).splitlines():
        k = re.match(r'^([A-Za-z_]+):\s*"?(.*?)"?\s*$', line)
        if k:
            meta[k.group(1)] = k.group(2)
    return meta, md[m.end():]


def _cells(line: str) -> list[str]:
    parts = re.split(r"(?<!\\)\|", line.strip())
    if parts and not parts[0].strip():
        parts = parts[1:]
    if parts and not parts[-1].strip():
        parts = parts[:-1]
    return [p.strip() for p in parts]


class _Blocks:
    def __init__(self, base: str):
        self.base = base
        self.blocks: list[dict] = []
        self.links: list[dict] = []
        self.refs: list[str] = []            # footnote ids in order of first use
        self.defs: dict[str, str] = {}       # footnote id -> raw markdown

    def para(self, raw: str):
        t, h = inline(raw, self.base, self.links, self.refs)
        t = re.sub(r"^Figure content \(added\):", "Figure description:", t)
        if t:
            self.blocks.append({"type": "paragraph", "text": t, "html": h})

    def parse(self, lines: list[str]):
        i, n = 0, len(lines)
        while i < n:
            line = lines[i]
            if not line.strip():
                i += 1; continue
            # footnote definition (continues over following lines and indented blocks)
            m = _FNDEF.match(line)
            if m:
                buf = [m.group(2)]
                i += 1
                while i < n:
                    if lines[i].strip() and not _FNDEF.match(lines[i]) and (lines[i - 1].strip() or lines[i].startswith(("    ", "\t"))):
                        buf.append(lines[i].strip() if not lines[i].startswith(("    ", "\t")) else lines[i][4:] if lines[i].startswith("    ") else lines[i][1:])
                        i += 1
                    elif not lines[i].strip() and i + 1 < n and lines[i + 1].startswith(("    ", "\t")):
                        buf.append(""); i += 1
                    else:
                        break
                self.defs[m.group(1)] = "\n".join(buf)
                continue
            m = _HEAD.match(line)
            if m:
                self.heading(len(m.group(1)), m.group(2)); i += 1; continue
            if line.lstrip().startswith("$$"):
                body = line.strip()[2:]
                if body.rstrip().endswith("$$") and body.strip() != "":
                    tex = body.rstrip()[:-2]; i += 1
                else:
                    buf = [body]; i += 1
                    while i < n and "$$" not in lines[i]:
                        buf.append(lines[i]); i += 1
                    if i < n:
                        buf.append(lines[i].split("$$")[0]); i += 1
                    tex = "\n".join(buf)
                self.equation(tex.strip()); continue
            if line.lstrip().startswith(">"):
                buf = []
                while i < n and lines[i].lstrip().startswith(">"):
                    buf.append(re.sub(r"^\s*>\s?", "", lines[i])); i += 1
                self.parse(buf); continue
            if line.lstrip().startswith("|"):
                buf = []
                while i < n and lines[i].lstrip().startswith("|"):
                    buf.append(lines[i]); i += 1
                self.table(buf); continue
            if re.match(r"^\s*!\[[^\]]*\]\([^)]*\)\s*$", line) or re.match(r"^\s*([-*_])(\s*\1){2,}\s*$", line):
                i += 1; continue                                  # image (its caption follows) or a rule
            m = _ITEM.match(line)
            if m:
                ordered = m.group(2) is not None
                items, cur = [], [m.group(3)]
                i += 1
                while i < n:
                    m2 = _ITEM.match(lines[i])
                    if m2 and (m2.group(2) is not None) == ordered:
                        items.append(cur); cur = [m2.group(3)]; i += 1
                    elif lines[i].strip() and (lines[i].startswith((" ", "\t")) or lines[i - 1].strip()) and not _HEAD.match(lines[i]):
                        cur.append(lines[i].strip()); i += 1
                    elif not lines[i].strip() and i + 1 < n and (_ITEM.match(lines[i + 1]) or lines[i + 1].startswith(("  ", "\t"))):
                        i += 1
                    else:
                        break
                items.append(cur)
                out = []
                for it in items:
                    t, h = inline(" ".join(it), self.base, self.links, self.refs)
                    if t:
                        out.append({"text": t, "html": h})
                if out:
                    self.blocks.append({"type": "list", "ordered": ordered, "items": out})
                continue
            buf = [line.strip()]
            i += 1
            while i < n and lines[i].strip() and not (_HEAD.match(lines[i]) or _FNDEF.match(lines[i])
                                                       or lines[i].lstrip().startswith(("$$", "|", ">"))
                                                       or re.match(r"^\s*!\[", lines[i])):
                buf.append(lines[i].strip()); i += 1
            self.para(" ".join(buf))

    def heading(self, hashes: int, raw: str):
        t, h = inline(raw, self.base, self.links, self.refs)
        if not t:
            return
        if hashes >= 2 and t.endswith((".", ":", "?")) and not re.match(r"\d", t):
            # run-in head ("Caveats."): a bold lead-in, not a chapter
            self.blocks.append({"type": "paragraph", "text": t, "html": f"<strong>{h}</strong>"})
            return
        m = re.match(r"^(\d+)\s+(\S.*)$", t)
        if m:                                                 # "1 Introduction" -> "1. Introduction"
            t = f"{m.group(1)}. {m.group(2)}"
            h = re.sub(r"^(\d+)\s+", r"\1. ", h)
        self.blocks.append({"type": "heading", "level": min(hashes + 1, 4), "text": t, "html": h})

    def equation(self, tex: str):
        spoken, _ = equation_speech(tex)
        shown = re.sub(r"\s*\\tag\{[^{}]*\}", "", tex).strip()
        tag = re.search(r"\\tag\{([^{}]*)\}", tex)
        label = f" <span class=\"eqno\">({H.escape(tag.group(1))})</span>" if tag else ""
        self.blocks.append({"type": "paragraph", "text": spoken,
                            "html": f"<code>{H.escape(shown, quote=False)}</code>{label}"})

    def table(self, rows_raw: list[str]):
        rows = [_cells(r) for r in rows_raw]
        rows = [r for r in rows if not all(re.match(r"^:?-{2,}:?$", c) or not c for c in r)]
        if not rows:
            return
        spoken, shown = [], []
        for r in rows:
            pair = [inline(c, self.base, self.links, self.refs) for c in r]
            spoken.append([p[0] for p in pair]); shown.append([p[1] for p in pair])
        html_ = "<table>" + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in shown) + "</table>"
        if sum(len(r) for r in rows) > MAX_TABLE_CELLS:
            self.blocks.append({"type": "paragraph",
                                "text": f"A table with {len(rows) - 1} rows appears here. It is not read aloud; it is in the full paper.",
                                "html": html_})
        else:
            self.blocks.append({"type": "table", "rows": spoken, "caption": "", "html": html_})


def _note_text(raw: str, base: str, links: list[dict]) -> tuple[str, str]:
    """A footnote's markdown (may hold several paragraphs and equations) as one (text, html)."""
    b = _Blocks(base)
    b.links = links
    b.parse(raw.split("\n"))
    texts, htmls = [], []
    for blk in b.blocks:
        if blk["type"] == "list":
            texts += [it["text"] for it in blk["items"]]; htmls += [it["html"] for it in blk["items"]]
        elif blk.get("text"):
            texts.append(blk["text"]); htmls.append(blk["html"])
    return " ".join(texts), " ".join(htmls)


def parse_paper(md: str, base: str) -> dict:
    """Blocks for the main text of a paper's Markdown edition.

    Returns {"meta", "blocks", "links", "note" (the title footnote, text+html or None),
             "footnotes" (a footnotes block or None), "left_out" (kinds of back matter not read)}.
    """
    meta, md = _front_matter(md.replace("\r\n", "\n"))
    lines = _strip_comments(md).split("\n")
    # ---- drop the title block (title, authors, series line, date): the episode intro reads those
    heads = [(i, _HEAD.match(l)) for i, l in enumerate(lines) if _HEAD.match(l)]
    tops = [(i, m.group(2)) for i, m in heads if len(m.group(1)) == 1]
    front: list[str] = []
    if tops and re.match(r"(?i)title\s*:", tops[0][1]):
        end = tops[1][0] if len(tops) > 1 else len(lines)
        front = lines[tops[0][0]:end]
        lines = lines[end:]
        tops = [(i - end, t) for i, t in tops[1:]]
    # ---- leave out the back matter: the reference list, appendices, supplementary material.
    # A short closing section after the references (say, competing interests) is still read.
    numbered = any(re.match(r"\d+\s", t) for _, t in tops)
    left_out: list[str] = []
    bounds = [i for i, _ in tops] + [len(lines)]
    body = lines[:bounds[0]] if tops else lines
    rest_is_back = False
    for k, (i, t) in enumerate(tops):
        plain = re.sub(r"[*_`]", "", t)
        if re.match(r"(?i)(references|bibliography|works cited)", plain):
            kind = "references"
        elif re.match(r"(?i)(supplement|online appendix)", plain):
            kind = "supplementary"
        elif _BACK.match(plain) or (numbered and re.match(r"[A-Z]\s+[A-Z]", plain)):
            kind = "appendix"
        else:
            kind = None
        if rest_is_back or kind:
            if kind and kind not in left_out:
                left_out.append(kind)
            if kind == "supplementary" or (kind == "appendix" and not numbered):
                rest_is_back = True          # its sections carry headings of their own
            continue
        body += lines[i:bounds[k + 1]]
    b = _Blocks(base)
    b.parse(body)
    # footnote definitions that sit in the title block (the authors' note) or the back matter
    extra = _Blocks(base)
    extra.parse([l for l in front if not _HEAD.match(l)])
    defs = {**extra.defs, **b.defs}
    note = None
    if "*" in defs:
        t, h = _note_text(defs["*"], base, b.links)
        note = {"text": t, "html": h} if t else None
    items = []
    for fid in b.refs:
        if fid == "*" or fid not in defs:
            continue
        t, h = _note_text(defs[fid], base, b.links)
        if t:
            items.append({"n": fid, "text": t, "html": h})
    return {"meta": meta, "blocks": b.blocks, "links": b.links, "note": note,
            "footnotes": {"type": "footnotes", "items": items} if items else None, "left_out": left_out}
