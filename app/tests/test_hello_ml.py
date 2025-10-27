from pathlib import Path
from typing import Any, Dict

from app.src.hello_ml import summarize


def test_summarize_basic(tmp_path: Path) -> None:
    csv = tmp_path / "s.csv"
    csv.write_text("a,b\n1,2\n3,4\n", encoding="utf-8")
    out: Dict[str, Any] = summarize(str(csv))
    assert out["rows"] == 2
    assert out["cols"] >= 2
