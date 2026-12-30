from duncan.download import download_package

def test_missing_version():
    assert download_package("requests", "0.0.0.0") is None

def test_real_version(tmp_path):
    path = download_package("requests", "2.32.3", dest_dir=tmp_path)
    assert path.exists()
