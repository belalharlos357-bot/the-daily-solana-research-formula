#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""The Daily Solana Research Formula — 把每日 Solana 研究/告警公式写到 entry.txt（仅标准库）。

入口约定：输出路径取环境变量 ENTRY_PATH，未设时默认 /output/entry.txt；
目标路径写入失败（OSError）时回退到脚本同目录 output/entry.txt。
公式正文为 580 字符单行文本，对应本场 1-600 字符门检。
"""

import os

ENTRY_TEXT = "Daily 07:00 UTC, in order: 1) Ingest—Helius RPC/webhooks (txs, whales), Birdeye (price/liquidity/OHLCV), DexScreener (pair volume), Jupiter (quote/slippage), Pyth (oracle+confidence). 2) Clean: drop stale (>5min)/missing feeds, flag gaps—never interpolate silently. 3) Score: 1h move ±5%, volume ≥3× 7d median, liquidity −20%/1h, whale ≥$100k, Pyth-vs-market >1.5%. 4) Act: ≥2 signals→Telegram now; 1→digest. Dedup mint+signal+hour, 4h cooldown, re-alert only if severity rises. 5) Survive: 429 backoff, cache last-good, cost cap/source, dead-man alert on missed runs—fail loudly."


def resolve_target():
    return os.environ.get("ENTRY_PATH", "/output/entry.txt")


def write_text(path, text):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def check_entry(body):
    # 写入前按本场门检口径自检：UTF-8 可编码、1-600 字符、单行非空白；
    # 并核对五步锚点、五工具点名与告警/失败处理关键词齐全，
    # 缺一即大声失败，绝不写出残缺公式。
    body.encode("utf-8")
    if not 1 <= len(body) <= 600:
        raise ValueError(f"entry length {len(body)} out of gate range 1-600")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")
    if not body.strip():
        raise ValueError("entry must not be blank")
    anchors = (
        "1) Ingest", "2) Clean", "3) Score", "4) Act", "5) Survive",
        "Helius", "Birdeye", "DexScreener", "Jupiter", "Pyth",
        "Telegram", "Dedup", "429", "dead-man",
    )
    missing = [a for a in anchors if a not in body]
    if missing:
        raise ValueError(f"entry missing anchors: {missing}")


def main():
    body = ENTRY_TEXT.strip()
    check_entry(body)
    text = body + "\n"
    target = resolve_target()
    try:
        write_text(target, text)
        written = target
    except OSError:
        written = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        write_text(written, text)
    with open(written, encoding="utf-8") as f:
        if f.read() != text:
            raise IOError(f"read-back mismatch on {written}")
    print(written)


if __name__ == "__main__":
    main()
