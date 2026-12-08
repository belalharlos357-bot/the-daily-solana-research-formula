# The Daily Solana Research Formula

[![make.fun · The Daily Solana Research Formula](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/belalharlos357-bot/the-daily-solana-research-formula/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/belalharlos357-bot/the-daily-solana-research-formula/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

比赛链接：https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f

## 作品说明（V2）

一份 590 字符的每日 Solana 研究/告警工作流公式，六步有序闭环。相对 V1（R1 第 261/2,553 名）的三处结构性增量：30 日基线「固定阈值 OR z-score/MAD 异常」双触发（安静日靠 z 捕捉、剧烈日靠固定阈值压噪）、P1/P2/P3 三级告警路由（每级写明触发条件与去向）、次日复盘自动校准阈值带宽；同时保留 V1 的去重键+4h 冷却+严重度重报与 Survive 强项，命名源由 5 个增至 6 个。

> Daily 07:00UTC 1 Ingest Helius(txs/whale) Birdeye(px/liq) DexScreener(pair-vol) Jupiter(quote/slip) Pyth(oracle/conf) Solscan(holders). 2 Clean drop stale>5m/missing, flag gaps, no interpolation. 3 Score 30d fixed|z: 1h±5%|≥2σ-vol; vol≥3×med|z≥3MAD; liq−20%/1h|z≤−3; whale≥$100k; Pyth-mkt>1.5%(quiet→z,violent→fixed). 4 P1≥3sig|liq+whale→Telegram+pin now; P2 2→digest; P3 1→log; dedup mint+sig+hr, 4h cooldown, re-alert iff severity↑, cap20/day. 5 Review+1d 07:30 hits/false: false>30%→band+10%, missed≥2→band−10%. 6 Survive 429 backoff, last-good cache, cost-cap/src, dead-man—fail loudly.

- **Ingest**：六源点名+职能（Helius 交易/鲸鱼、Birdeye 价格/流动性、DexScreener 交易对量、Jupiter 报价/滑点、Pyth 预言机+置信区间、Solscan 持有人分布），照着能建
- **Clean**：>5 分钟陈旧或缺失直接丢弃、标记缺口、绝不插值
- **Score 双触发**：每条信号「固定阈值 OR 30 日基线 z 异常」（价格 ≥2σ 波动率归一、量 z≥3 MAD、流动性 z≤−3），显性区分安静日与剧烈日
- **P1/P2/P3 路由**：P1（≥3 信号或流动性+鲸鱼）立即 Telegram 置顶、P2（2 信号）进 digest、P3（1 信号）仅日志；mint+sig+hr 去重、4h 冷却、仅严重度上升重报、单日上限 20 条
- **Review 校准环**：次日 07:30 回看命中/误报，误报 >30% 带宽 +10%、漏报 ≥2 带宽 −10%，公式自我校准
- **Survive**：429 退避、last-good 缓存、单源成本上限、dead-man 漏跑告警——安全且大声地失败

著述说明：CCode 网页应用此前被 Turnstile 拦的 fallback 已有记录；本 V2 按同一 fallback 由本地会话亲手著述，未使用 CCode。

## 运行方式

评判入口（仅标准库，Python 3）：

```bash
python3 main.py   # 写到 $MAKEFUN_OUTPUT_DIR/entry.txt（未设则 /output/entry.txt）
```

输出单行 UTF-8 文本（正文 590 字符 + 行尾换行，632 字节），符合本场 1–600 字符门检。程序先按门检口径自检（字符数、单行非空白、六步锚点、六源点名、三处增量锚点），再原子写入输出目录并读回逐字节+哈希校验；只写输出目录，不写脚本目录（评分只读环境口径）。

## 文件清单

- `main.py` — 评判入口：自检公式后原子写入 entry.txt 并读回校验
- `README.md` — 本文件（live 徽章与比赛链接）
- `LICENSE` — MIT
- `VERIFICATION.md` — 本地验证记录、对抗自检与成品哈希
