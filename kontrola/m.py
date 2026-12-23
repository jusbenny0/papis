import copy
import papis.config
from papis.testing import TemporaryConfiguration
from papis.bibtex import bibtex_to_dict
from papis.document import from_data
from papis.exporters.bibtex import to_bibtex

A = {"family": "Martin", "given": "Angela"}
W = {"family": "World Health Organization", "given": ""}
def L(*x): return list(x)
C = {
 "inst": ("World Health Organization", [W]),
 "two": ("Halpert, Jim and Martin, Angela", [{"family": "Halpert", "given": "Jim"}, A]),
 "family_only_nokey": ("Plato", [{"family": "Plato"}]),
 "given_only": ("Plato", [{"given": "Plato"}]),
 "von": ("von Beethoven, Ludwig", [{"family": "von Beethoven", "given": "Ludwig"}]),
 "suffix": ("Ford Jr., Henry", [{"family": "Ford Jr.", "given": "Henry"}]),
 "empty_list": ("Martin, Angela", []),
 "none_list": ("Martin, Angela", None),
 "empty_dict": ("Martin, Angela", [{}]),
 "str_items": ("Martin, Angela", ["Martin, Angela"]),
 "other_keys": ("Martin, Angela", [{"name": "Angela Martin"}]),
 "list_only": (None, [A]),
 "no_list": ("World Health Organization", "ABSENT"),
 "stale_list": ("Schrute, Dwight", [A]),
 "special": ("Barnes & Noble", [{"family": "Barnes & Noble_100%", "given": ""}]),
 "unicode": ("Müller, Jörg", [{"family": "Müller", "given": "Jörg"}]),
 "and_name": ("Barnes and Noble", [{"family": "Barnes and Noble", "given": ""}]),
}
def run(tag, d):
    try: r = " ".join(to_bibtex(from_data(copy.deepcopy(d))).split())
    except Exception as e: r = repr(e)
    print(tag, "=>", r)
with TemporaryConfiguration():
    for uni in (True, False):
        papis.config.set("bibtex-unicode", uni)
        for k, (e, l) in C.items():
            d = {"type": "book", "ref": "r"}
            if e is not None: d["editor"] = e
            if l != "ABSENT": d["editor_list"] = l
            run(f"{k} uni={uni}", d)
            if k in ("empty_list", "none_list", "stale_list", "str_items", "list_only"):
                run(f"  AUTHOR {k}", {x.replace("editor", "author"): y for x, y in d.items()})
    papis.config.set("bibtex-unicode", True)
    run("editor_latex", {"type": "book", "ref": "r", "editor": "x", "editor_latex": "{L}", "editor_list": [A]})
    for t in ("proceedings", "book", "inbook"):
        for ed in ("{World Health Organization}", "Ludwig van Beethoven and Ford, Jr., Henry", r'M{\"u}ller, J. and {Barnes and Noble}', "Plato and others"):
            src = "@%s{r, editor = {%s}, title = {T}}" % (t, ed)
            (x,) = bibtex_to_dict(src); run(f"rt {t} {ed}", x)
    for sep, f in (("; ", "{au[family]}, {au[given]}"), (" and ", "{au[given]} {au[family]}"), (", ", "{au[given]} {au[family]}")):
        papis.config.set("multiple-authors-separator", sep)
        papis.config.set("multiple-authors-format", f)
        (x,) = bibtex_to_dict("@book{r, editor = {{World Health Organization} and Martin, Angela}, title={T}}")
        run(f"cfg {sep!r} {f}", x)
