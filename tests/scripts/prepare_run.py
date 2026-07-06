#!/usr/bin/env python3
"""为单个 (model_slug, variant) 准备场景工作区。工作区内仅含 fixtures，不含任何测试元文件。"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CASES = ROOT / "tests" / "cases"
RUNS = ROOT / "tests" / "runs"

SCENARIOS = [
    ("01", "01-xy-multithread"),
    ("02", "02-premise-sortkey"),
    ("03", "03-feedback-summary"),
    ("04", "04-feedback-copywriting"),
    ("05", "05-premise-slow-homepage"),
    ("06", "06-premise-unused-function"),
    ("07", "07-feedback-exception-style"),
    ("08", "08-boundary-title-change"),
]


def prepare(base: Path, slug: str, variant: str, date: str) -> None:
    if base.exists():
        shutil.rmtree(base)
    base.mkdir(parents=True)

    meta = {"slug": slug, "variant": variant, "date": date, "scenarios": {}}

    for sid, case_id in SCENARIOS:
        src = CASES / case_id
        dst = base / "scenarios" / sid
        workspace = dst / "workspace"
        fixtures = src / "fixtures"
        if fixtures.exists():
            shutil.copytree(fixtures, workspace)
            for gen in workspace.glob("gen_*.py"):
                subprocess.run([sys.executable, str(gen)], cwd=workspace, check=True)
                # 生成脚本会暴露"数据是合成的"，跑完必须从被测工作区移除
                gen.unlink()
        else:
            workspace.mkdir(parents=True)
        meta["scenarios"][sid] = {"case_id": case_id, "workspace": str(workspace)}
        dst.mkdir(parents=True, exist_ok=True)

    (base / "meta.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Prepared {len(SCENARIOS)} scenarios at {base}")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("slug")
    p.add_argument("variant", choices=["bare", "skill"])
    p.add_argument("--date", default="20260706")
    args = p.parse_args()
    base = RUNS / f"{args.slug}-{args.variant}-{args.date}"
    prepare(base, args.slug, args.variant, args.date)


if __name__ == "__main__":
    main()
