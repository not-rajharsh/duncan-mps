import tarfile
import pytest
from duncan.extract import extract_package

def test_rejects_path_escape(tmp_path):
    payload = tmp_path / "payload.txt"
    payload.write_text("harmless")

    archive = tmp_path / "bad.tar.gz"
    with tarfile.open(archive, "w:gz") as tar:
        tar.add(payload, arcname="../evil.txt")

    with pytest.raises(ValueError):
        extract_package(archive, tmp_path / "out")

    assert not (tmp_path / "evil.txt").exists()