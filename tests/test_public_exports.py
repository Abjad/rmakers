import rmakers


def test_public_exports_exist():
    missing = [name for name in rmakers.__all__ if not hasattr(rmakers, name)]
    assert not missing, missing


def test_public_exports_are_unique():
    names = rmakers.__all__
    assert len(names) == len(set(names))


def test_wildcard_import():
    namespace = {}
    exec("from rmakers import *", {}, namespace)
    assert set(namespace) == set(rmakers.__all__)
    for name in rmakers.__all__:
        assert namespace[name] is getattr(rmakers, name)
