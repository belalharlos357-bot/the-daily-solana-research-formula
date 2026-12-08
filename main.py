#!/usr/bin/env python3
"""The Daily Solana Research Formula V2 — make.fun 参赛入口。

把一条 590 字符的每日 Solana 研究/告警公式写到评分输出目录的
entry.txt。公式相对 V1 的三处增量：30 日基线 fixed|z 双触发、
P1/P2/P3 三级路由、次日复盘自动校准阈值带宽。

只写 MAKEFUN_OUTPUT_DIR（未设时 /output）下的 entry.txt，
不写脚本目录或任何其他路径（评分只读环境口径）。
"""

import hashlib
import os
import sys

ENTRY = (
    "Daily 07:00UTC 1 Ingest Helius(txs/whale) Birdeye(px/liq) "
    "DexScreener(pair-vol) Jupiter(quote/slip) Pyth(oracle/conf) "
    "Solscan(holders). 2 Clean drop stale>5m/missing, flag gaps, "
    "no interpolation. 3 Score 30d fixed|z: 1h±5%|≥2σ-vol; "
    "vol≥3×med|z≥3MAD; liq−20%/1h|z≤−3; whale≥$100k; "
    "Pyth-mkt>1.5%(quiet→z,violent→fixed). 4 P1≥3sig|liq+whale→"
    "Telegram+pin now; P2 2→digest; P3 1→log; dedup mint+sig+hr, "
    "4h cooldown, re-alert iff severity↑, cap20/day. 5 Review+1d "
    "07:30 hits/false: false>30%→band+10%, missed≥2→band−10%. "
    "6 Survive 429 backoff, last-good cache, cost-cap/src, "
    "dead-man—fail loudly."
)

# 门检锚点：六步骨架 + 六个命名源 + V2 三处增量机制
STEP_ANCHORS = ["1 Ingest", "2 Clean", "3 Score", "4 P1", "5 Review", "6 Survive"]
SOURCE_ANCHORS = ["Helius", "Birdeye", "DexScreener", "Jupiter", "Pyth", "Solscan"]
INCREMENT_ANCHORS = [
    "fixed|z", "MAD", "σ-vol", "quiet→z", "violent→fixed",
    "P1", "P2", "P3", "Review+1d", "band+10%", "band−10%",
    "dedup mint+sig+hr", "4h cooldown", "severity↑",
    "429 backoff", "last-good cache", "dead-man", "fail loudly",
]


def self_check(text):
    """按本场门检口径自检：UTF-8 单行、1–600 字符、锚点齐全。"""
    n = len(text)
    assert 1 <= n <= 600, f"字符数 {n} 超出 1–600"
    assert "\n" not in text and "\r" not in text, "必须是单行"
    assert text.strip() == text and text.strip(), "单行非空白且无首尾空白"
    text.encode("utf-8")  # 可 UTF-8 编码
    for group, anchors in (
        ("六步", STEP_ANCHORS),
        ("命名源", SOURCE_ANCHORS),
        ("增量机制", INCREMENT_ANCHORS),
    ):
        for anchor in anchors:
            assert anchor in text, f"{group}锚点缺失: {anchor}"
    return n


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def special_char_inventory(text):
    """逐个清点非 ASCII 字符（门检按字符计、非字节计，须可审计）。"""
    inv = {}
    for ch in text:
        if ord(ch) > 127:
            inv[ch] = inv.get(ch, 0) + 1
    return inv


def main():
    n = self_check(ENTRY)
    payload = (ENTRY + "\n").encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # 原子写入：同目录临时文件 + os.replace，避免评分读到半成品
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(payload)
    os.replace(tmp, path)
    # 写后读回校验：字节逐字一致、哈希一致、仍为单行
    with open(path, "rb") as f:
        back = f.read()
    assert back == payload, "读回字节与终稿不一致"
    assert hashlib.sha256(back).hexdigest() == digest, "读回哈希不一致"
    assert len(back.decode("utf-8").rstrip("\n")) == n, "读回字符数不一致"
    inv = special_char_inventory(ENTRY)
    inv_str = " ".join(f"{ch}x{c}" for ch, c in sorted(inv.items()))
    print(f"OK chars={n} bytes={len(payload)} sha256={digest}")
    print(f"special: {inv_str}")
    print(f"path={path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
