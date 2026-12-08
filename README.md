# The Daily Solana Research Formula

[![make.fun · The Daily Solana Research Formula](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/belalharlos357-bot/the-daily-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/belalharlos357-bot/the-daily-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

比赛链接：https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f

## 作品说明

一份 580 字符的每日 Solana 研究/告警工作流公式，五步编号与评委五条权重一一对应：

> Daily 07:00 UTC, in order: 1) Ingest—Helius RPC/webhooks (txs, whales), Birdeye (price/liquidity/OHLCV), DexScreener (pair volume), Jupiter (quote/slippage), Pyth (oracle+confidence). 2) Clean: drop stale (>5min)/missing feeds, flag gaps—never interpolate silently. 3) Score: 1h move ±5%, volume ≥3× 7d median, liquidity −20%/1h, whale ≥$100k, Pyth-vs-market >1.5%. 4) Act: ≥2 signals→Telegram now; 1→digest. Dedup mint+signal+hour, 4h cooldown, re-alert only if severity rises. 5) Survive: 429 backoff, cache last-good, cost cap/source, dead-man alert on missed runs—fail loudly.

- **Ingest**：五工具点名并写清各自贡献（Helius 交易/鲸鱼、Birdeye 价格/流动性/OHLCV、DexScreener 交易对量、Jupiter 报价/滑点、Pyth 预言机+置信区间），照着能建、不用猜
- **Clean**：>5 分钟陈旧或缺失数据直接丢弃并标记缺口，绝不静默插值
- **Score**：五条可执行阈值（1h ±5%、量 ≥3× 7 日中位、流动性 −20%/1h、鲸鱼 ≥$100k、预言机偏离 >1.5%）
- **Act**：≥2 信号立即 Telegram、1 信号进 digest；mint+signal+hour 去重键、4h 冷却、仅严重度上升才重报，抑制重复与低价值告警
- **Survive**：429 退避、last-good 缓存、单源成本上限、漏跑 dead-man 告警——安全且大声地失败

著述说明：CCode 网页应用此前被 Turnstile 拦，本条目按 fallback 由本地会话亲手著述，未使用 CCode。

## 运行方式

评判入口（仅标准库，Python 3）：

```bash
python3 main.py   # 把公式写到 $ENTRY_PATH（未设则 /output/entry.txt）并打印路径
```

输出为单行 UTF-8 文本（580 字符 + 行尾换行），符合本场 1–600 字符门检；写入前程序按门检口径自检（字符数、单行非空白、五步锚点与五工具点名齐全），写后读回校验。目标路径写入失败时回退到脚本同目录 `output/entry.txt`。

## 文件清单

- `main.py` — 评判入口：自检公式后写入 entry.txt
- `README.md` — 本文件（live 徽章与比赛链接）
- `LICENSE` — MIT
- `VERIFICATION.md` — 本地验证记录与成品哈希
