"""Name a Tiny Holiday 参赛入口，140 字符内。"""
from pathlib import Path

LINE = (
    "National Almost-Friday Eve: finish one tiny thing, then ceremonially "
    "do nothing for exactly ten minutes."
)


# 修订：庆祝方式今天就能做，十分钟仪式感。
def main() -> None:
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
