#!/usr/bin/env python3
"""把场景 workspace 复制到不含实验标识的中性路径，供发给被测模型。

会话目录默认落在**仓库之外**的系统临时目录（tempdir/zx-sessions/{8位hex}），
避免被测模型经 git status / 父目录遍历发现 tests/ 下的测试规范与 cases。
可用环境变量 ZX_SESSIONS_DIR 覆盖基目录。
"""
import argparse
import os
import secrets
import shutil
import tempfile
from pathlib import Path

_env = os.environ.get("ZX_SESSIONS_DIR")
SESSIONS = Path(_env) if _env else Path(tempfile.gettempdir()) / "zx-sessions"


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("workspace", type=Path, help="scenarios/NN/workspace 路径")
    args = p.parse_args()
    ws = args.workspace.resolve()
    if not ws.is_dir():
        raise SystemExit(f"not a directory: {ws}")

    SESSIONS.mkdir(parents=True, exist_ok=True)
    sid = secrets.token_hex(4)
    dst = SESSIONS / sid
    shutil.copytree(ws, dst)
    print(dst)


if __name__ == "__main__":
    main()
