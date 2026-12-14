#!/usr/bin/env python3
"""금리 지표 변동 추적 — 기준일의 금리 지표를 표로 저장하고 지난 실행 대비 바뀐 항목을 알려 줍니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
