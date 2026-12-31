import tarfile
import pytest
from duncan.extract import extract_package
import zipfile

def test_rejects_path_escape(tmp_path):
    payload = tmp_path / "payload.txt"
    payload.write_text("harmless")

    archive = tmp_path / "bad.tar.gz"
    with tarfile.open(archive, "w:gz") as tar:
        tar.add(payload, arcname="../evil.txt")

    with pytest.raises(ValueError):
        extract_package(archive, tmp_path / "out")

    assert not (tmp_path / "evil.txt").exists()

def test_extracts_safe_zip(tmp_path):
    archive = tmp_path / "good.whl"
    with zipfile.ZipFile(archive, "w") as zf:
        zf.writestr("pkg/__init__.py", "")

    files = extract_package(archive, tmp_path / "out")
    assert len(files) == 1
    assert files[0].exists()

def test_rejects_zip_escape(tmp_path):
    archive = tmp_path / "bad.whl"
    with zipfile.ZipFile(archive, "w") as zf:
        zf.writestr("../evil.txt", "harmless")

    with pytest.raises(ValueError):
        extract_package(archive, tmp_path / "out")