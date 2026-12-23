from pathlib import Path

import neurocore


def test_import_uses_local_source():
    root = Path(__file__).resolve().parents[1]
    expected = root / "src" / "neurocore" / "__init__.py"
    assert Path(neurocore.__file__).resolve() == expected
