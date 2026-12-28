from pathlib import Path
import pytest
from session_management import storage


def test_storage(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "__file__", str(tmp_path / "storage.py"))
    path = storage.database_path()
    assert path == Path(tmp_path, ".sessions", "conversation.db")
    assert path.parent.is_dir()
    with pytest.raises(ValueError):
        storage.database_path("../outside")
