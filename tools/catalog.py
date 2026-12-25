"""Build the README skill index with Python 3.8+ and no dependencies."""
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
START, END = "<!-- catalog:start -->", "<!-- catalog:end -->"


def entry(folder):
    slug = folder.name
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) or len(slug) > 64:
        raise SystemExit(f"不合規的技能目錄名稱 {slug}")
    skill = (folder / "SKILL.md").read_text(encoding="utf-8").splitlines()
    if not skill or skill[0] != "---" or "---" not in skill[1:]:
        raise SystemExit(f"{slug} 缺少 YAML 標頭")
    header = skill[1:skill.index("---", 1)]
    if f"name: {slug}" not in header or not any(
        re.fullmatch(r"description: .+", line) for line in header
    ):
        raise SystemExit(f"{slug} 請依範本填入 name 和單行 description")
    lines = (folder / "README.md").read_text(encoding="utf-8").splitlines()

    def field(prefix):
        values = [line[len(prefix):].strip() for line in lines if line.startswith(prefix)]
        if len(values) != 1 or not values[0]:
            raise SystemExit(f"{slug} 使用說明需要一個 {prefix} 欄位")
        return values[0].replace("|", "&#124;")

    base = f"skills/{slug}"
    return (f"| {field('分類｜')} | {field('# ')} | {field('用途｜')} | "
            f"[使用說明]({base}/README.md) · [SKILL.md]({base}/SKILL.md) |")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="只檢查，不寫檔")
    args = parser.parse_args()
    path = ROOT / "README.md"
    text = path.read_text(encoding="utf-8")
    if text.count(START) != 1 or text.count(END) != 1 or text.index(START) >= text.index(END):
        raise SystemExit("請檢查 README.md 的目錄標記")
    rows = sorted(entry(d) for d in (ROOT / "skills").iterdir() if d.is_dir())
    table = "\n".join(["| 分類 | 技能 | 用途 | 文件 |", "|---|---|---|---|", *rows])
    result = text.split(START)[0] + START + "\n" + table + "\n" + END + text.split(END)[1]
    if result != text:
        if args.check:
            raise SystemExit("目錄未同步，請執行 python3 tools/catalog.py")
        path.write_text(result, encoding="utf-8")
    print(f"技能目錄共 {len(rows)} 項")


if __name__ == "__main__":
    main()
