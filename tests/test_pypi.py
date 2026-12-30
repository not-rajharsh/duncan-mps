from duncan.pypi import get_package_info

def test_existing_package():
    package = "requests"
    results = get_package_info(package)
    assert results["name"] == package

def test_missing_package():
    package = "not_package"
    out = get_package_info(package)
    assert out is None
