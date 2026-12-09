import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent
ENTRY = Path("/output/entry.txt")
FINAL = 'Four interviewers stared when they asked why I\'d left: "Promoted— sorry, fired, fired."'
COUNTING = "This funeral needs snacks"
UPGRADE = 'Four interviewers staring when they asked why I left, I said, "Fired— laid off, I mean, sorry, laid off."'


def run_main():
    subprocess.run([sys.executable, str(ROOT / "main.py")], check=True, cwd=ROOT)
    return ENTRY.read_bytes()


def test_gate_is_one_line_1_to_140_chars():
    text = run_main().decode("utf-8")
    assert text == FINAL
    assert 1 <= len(text) <= 140, len(text)
    assert "\n" not in text and "\r" not in text
    assert text.strip() == text


def test_quoted_speech_regret_and_no_names():
    text = ENTRY.read_text(encoding="utf-8")
    m = re.search(r'"[^"]{3,}"', text)
    assert m, "direct speech quote required"
    quote = m.group(0)
    assert re.search(r"\bfired\b", quote, re.I)
    assert re.search(r"\bsorry\b", quote, re.I), "regret legible inside the quote"
    body = text.replace(quote, "")
    assert not re.search(r"\b[A-Z][a-z]+\b", body[1:]), "no real names in context"
    assert text.count('"') == 2


def test_deterministic_and_differs_from_both_disk_mains():
    a, b = run_main(), run_main()
    assert a == b
    assert a.decode() not in (COUNTING, UPGRADE)


def test_main_imports_no_network():
    source = (ROOT / "main.py").read_text(encoding="utf-8")
    for banned in ("socket", "urllib", "requests", "http"):
        assert banned not in source


if __name__ == "__main__":
    test_gate_is_one_line_1_to_140_chars(); print("PASS gate")
    test_quoted_speech_regret_and_no_names(); print("PASS speech/regret/names")
    test_deterministic_and_differs_from_both_disk_mains(); print("PASS deterministic")
    test_main_imports_no_network(); print("PASS no-network")
