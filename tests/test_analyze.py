from duncan.analyze import find_imports

def test_finds_imports(tmp_path):
    sample = tmp_path / "sample.py"
    sample.write_text("import os\nfrom codecs import open\n")

    details = [f["detail"] for f in find_imports(sample)]
    assert details == ["os", "codecs.open"]