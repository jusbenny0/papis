import papis.bibtex, papis.config
from papis.testing import TemporaryConfiguration
from papis.bibtex import bibtex_to_dict, author_list_to_author
from papis.document import from_data
from papis.exporters.bibtex import to_bibtex
J = {"family": "Halpert", "given": "Jim"}; O = {"family": "others", "given": ""}
with TemporaryConfiguration():
    for uni in (True, False):
        papis.config.set("bibtex-unicode", uni)
        for key in ("author", "editor"):
            for n in ("Plato and others", "Smith, John and others", "{WHO Org} and Smith, J. and others", "Smith, John and Others", "Smith, John and {others}", "others", "others and Smith, John"):
                (x,) = bibtex_to_dict("@book{r, %s = {%s}, title = {T}}" % (key, n))
                print(uni, key, n, "=>", x.get(key + "_list"), "=>", " ".join(to_bibtex(from_data(x)).split()))
    d = from_data({"ref": "r"})
    for l in ([J, O], [J, dict(O), {}], [{}, O], [J, O, O], [O, J, O], [J, {"family": "others"}], [J, {"given": "others"}], [J, {"family": "others", "given": None}]):
        print("list", l, "=>", author_list_to_author(d, l))
