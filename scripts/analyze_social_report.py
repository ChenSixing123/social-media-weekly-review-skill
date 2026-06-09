#!/usr/bin/env python3
"""社媒投放复盘 CSV 基础汇总脚本。

脚本只使用 Python 标准库，便于在最小 Codex 环境中运行。

用法：
  python analyze_social_report.py data.csv --start 2026-05-11 --end 2026-05-17
"""

from __future__ import annotations

import argparse
import csv
import json
from datetime import datetime, timedelta
from pathlib import Path


ALIASES = {
    "date": ["视频发布时间", "发布时间", "发布日期", "笔记发布时间"],
    "video_id": ["视频ID", "笔记ID", "内容ID"],
    "creator_id": ["抖音号UID", "抖音号", "小红书号", "达人ID", "作者ID"],
    "creator_name": ["抖音号名称", "达人名称", "作者名称", "昵称"],
    "level": ["视频带货力等级", "带货力等级", "达人等级"],
    "gmv": ["视频总成交价值(元)", "视频总成交价值", "GMV", "成交金额"],
    "plays": ["视频播放次数", "播放量", "曝光量", "阅读量"],
    "store_exposure": ["门店页曝光次数", "门店页曝光"],
    "product_exposure": ["商品页曝光次数", "商品页曝光"],
    "orders": ["视频直接成交券数", "成交券数", "订单数"],
    "redemption_amount": ["视频核销金额", "核销金额"],
    "redemption_count": ["视频核销券数", "核销券数"],
    "refund_amount": ["视频退款金额", "退款金额"],
    "refund_count": ["视频退款券数", "退款券数"],
    "commission": ["结算佣金", "佣金"],
}


def pick(headers: list[str], key: str, override: str | None = None) -> str | None:
    if override and override in headers:
        return override
    for name in ALIASES[key]:
        if name in headers:
            return name
    return None


def to_number(value: str | int | float | None) -> float:
    if value is None:
        return 0.0
    text = str(value).strip().replace(",", "").replace("%", "")
    if not text:
        return 0.0
    try:
        return float(text)
    except ValueError:
        return 0.0


def parse_date(value: str) -> datetime | None:
    text = str(value).strip()
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d", "%Y/%m/%d %H:%M", "%Y/%m/%d"):
        try:
            return datetime.strptime(text, fmt)
        except ValueError:
            pass
    return None


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader.fieldnames or []), list(reader)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("file")
    parser.add_argument("--start")
    parser.add_argument("--end")
    parser.add_argument("--date-field")
    parser.add_argument("--creator-field")
    parser.add_argument("--video-field")
    args = parser.parse_args()

    path = Path(args.file)
    if path.suffix.lower() != ".csv":
        raise SystemExit("当前脚本支持 CSV。XLSX 请先导出为 CSV，或使用具备表格解析能力的运行环境。")

    headers, rows = read_csv(path)
    date_col = pick(headers, "date", args.date_field)
    creator_col = pick(headers, "creator_id", args.creator_field)
    video_col = pick(headers, "video_id", args.video_field)
    cols = {key: pick(headers, key) for key in ALIASES}

    start = datetime.fromisoformat(args.start) if args.start else None
    end = datetime.fromisoformat(args.end) + timedelta(days=1) if args.end else None
    if date_col and (start or end):
        filtered = []
        for row in rows:
            dt = parse_date(row.get(date_col, ""))
            if not dt:
                continue
            if start and dt < start:
                continue
            if end and dt >= end:
                continue
            filtered.append(row)
        rows = filtered

    def total(key: str) -> float | None:
        col = cols.get(key)
        if not col:
            return None
        return sum(to_number(row.get(col)) for row in rows)

    gmv = total("gmv") or 0.0
    plays = total("plays") or 0.0
    redemption = total("redemption_amount")
    refund = total("refund_amount")

    summary = {
        "rows": len(rows),
        "date_field": date_col,
        "creator_field": creator_col,
        "video_field": video_col,
        "unique_videos": len({row.get(video_col, "") for row in rows if video_col}) if video_col else None,
        "unique_creators": len({row.get(creator_col, "") for row in rows if creator_col}) if creator_col else None,
        "gmv": gmv if cols.get("gmv") else None,
        "plays": plays if cols.get("plays") else None,
        "orders": total("orders"),
        "redemption_amount": redemption,
        "refund_amount": refund,
        "commission": total("commission"),
        "available_columns": cols,
        "missing_core_fields": [k for k in ["date", "creator_id", "video_id", "gmv", "plays"] if not cols.get(k)],
    }

    if gmv and redemption is not None:
        summary["redemption_rate_amount"] = redemption / gmv
    if gmv and refund is not None:
        summary["refund_rate_amount"] = refund / gmv
    if plays and gmv:
        summary["gmv_per_1000_plays"] = gmv / plays * 1000

    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
