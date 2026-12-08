# VERIFICATION — The Daily Solana Research Formula

比赛：`u-cukimbekk-the-daily-solana-research-formula-6210d10f`（$2 付 10 名，免费）
开赛 2026-12-08 08:05 CST，截止 2026-12-09 08:05 CST，盲评 R1 2026-12-08 16:05 CST。
状态：**未提交、等 LI 确认（已交 0/6）**。本文件只记录构建与本地验证，未建 GitHub 仓库、未推送、未提交 make.fun、未改 loop-state.json。

## 著述方式与 fallback 说明

CCode 网页应用此前被 Turnstile 拦（2026-12-07 记录）。按简报 fallback 条款，本次由 builder 在本机亲手著述全部文件，未使用 CCode，不声称用过 CCode。构建会话在开赛（08:05 CST）之后开始（会话 10:20 CST）。main.py 分两次真实写入著述：先 write 完整首版（正文 + ENTRY_PATH 路径解析 + 写入回退），跑自检（py_compile、实跑、与简报原稿逐字比对）后，再 edit 中段做真实改进——新增 `check_entry` 门检自检（字符数 1–600、单行非空白、五步锚点/五工具点名/告警与失败处理关键词齐全性）与写后读回校验；edit 未动正文（ENTRY_TEXT），改后全量重验。按任务指示读了简报与两份格式参考（`ts-prompt-formula-src/main.py` 的路径约定口径、`gps-src` 的 README/LICENSE 格式），代码逻辑为本会话新写。

## 终稿与改动说明

终稿以简报推荐稿为基线，逐词复核后**无改动、原样采用**（程序实测 `ENTRY_TEXT == 简报原稿` 为 True）。复核结论：五步与评委五条权重一一对应，任一删改都会损失一个阈值、去重规则或失败处理机制；字符数实测 580（简报标注 580，实测吻合），距目标 ≤585 有 5 字符余量、距硬上限 600 有 20 字符余量，无须为压字数改词。终稿全文：

```
Daily 07:00 UTC, in order: 1) Ingest—Helius RPC/webhooks (txs, whales), Birdeye (price/liquidity/OHLCV), DexScreener (pair volume), Jupiter (quote/slippage), Pyth (oracle+confidence). 2) Clean: drop stale (>5min)/missing feeds, flag gaps—never interpolate silently. 3) Score: 1h move ±5%, volume ≥3× 7d median, liquidity −20%/1h, whale ≥$100k, Pyth-vs-market >1.5%. 4) Act: ≥2 signals→Telegram now; 1→digest. Dedup mint+signal+hour, 4h cooldown, re-alert only if severity rises. 5) Survive: 429 backoff, cache last-good, cost cap/source, dead-man alert on missed runs—fail loudly.
```

五条权重打满核对：①五步编号有序公式（Ingest→Clean→Score→Act→Survive，"in order" 明示顺序）；②五工具点名且各带括号职能（Helius RPC/webhooks、Birdeye 价格/流动性/OHLCV、DexScreener 交易对量、Jupiter 报价/滑点、Pyth 预言机+置信区间）；③每日闭环（07:00 UTC 定时、五步顺序、≥2 信号立即告警 / 1 信号进 digest 的决定分支）；④告警设计（五条真实阈值 + Telegram/digest 双路由 + mint+signal+hour 去重键 + 4h 冷却 + 仅严重度上升才重报）；⑤真实世界行为（429 退避、last-good 缓存、单源成本上限、漏跑 dead-man 告警、fail loudly 收尾）。

## 本地验证实测（2026-12-08 本机实测，定版文件）

1. **编译**：`python3 -m py_compile main.py` 通过。
2. **字符数与编码**：entry.txt 正文 580 字符（含尾随换行 581），UTF-8 字节数 601（含换行）；UTF-8 解码通过、单行、非纯空白。硬上限 600 通过（余量 20 字符），目标 ≤585 通过（余量 5 字符）。特殊字符清单（均为单码点、各计 1 字符）：—（U+2014）×3、≥（U+2265）×3、→（U+2192）×2、±（U+00B1）×1、×（U+00D7）×1、−（U+2212）×1。
3. **两跑一致性**：程序连跑两次（不同 ENTRY_PATH），输出逐字节一致（`cmp` 无差异）。
   - run1 SHA256: `ec7acbf1922bdd42db3064320e8c3767c427079a478650989b8ec86b3bb907c9`
   - run2 SHA256: `ec7acbf1922bdd42db3064320e8c3767c427079a478650989b8ec86b3bb907c9`
   - 默认入口（不设 ENTRY_PATH）实跑写入 `/output/entry.txt` 成功，哈希同上；不可写目标（`/proc/...`）触发回退写入脚本同目录 `output/entry.txt` 成功，哈希同上（回退测试产物已清理）。
4. **自检负测**：`check_entry` 对超长（601 字符）、纯空白、多行、缺锚点四种坏输入均正确抛错拒绝；对终稿正文正常通过。写入后读回校验在全部实跑中通过。
5. **耗时**：精确入口 `python3 main.py` 实测 real 0.036s。程序仅做一次字符串写文件，远低于任何合理时间预算（第 20 条口径：无临界耗时风险）。
6. **定版哈希（第 16 条测交同哈希锚点）**：
   - `main.py` SHA256: `2947b84e7867ef6f721ae8859cf6e00d04461616813e937933c76b99c94a0768`
   - `entry.txt` SHA256: `ec7acbf1922bdd42db3064320e8c3767c427079a478650989b8ec86b3bb907c9`
   - 提交时必须校验提交文件与此哈希一致；改一字即新版、须重验（含重测字符数）。

## 内容事实核查（第 18 条，逐条对照简报核实表）

| 终稿用词 | 核查结论 |
|---|---|
| Helius RPC/webhooks (txs, whales) | 属实：Helius 为 Solana RPC/索引服务商，提供 RPC、webhooks、DAS API；括号为经其获取交易与大额转账活动的职能概括，未声称具体端点或参数 |
| Birdeye (price/liquidity/OHLCV) | 属实：Solana 代币价格/流动性/OHLCV 数据平台，三词逐一对应 |
| DexScreener (pair volume) | 属实：DEX 交易对行情聚合，提供 pair volume/liquidity |
| Jupiter (quote/slippage) | 属实：Solana 主流聚合器，提供 swap quote/路由与滑点信息 |
| Pyth (oracle+confidence) | 属实：预言机网络，提供价格 + 置信区间（confidence） |
| Telegram | 属实：真实消息平台，作告警路由通道（通用职能，无 API 细节声称） |
| 429 backoff | 属实：HTTP 429 Too Many Requests 为真实状态码，退避为标准限流处置 |
| mint（去重键） | 属实：Solana 代币 mint 地址为真实术语 |
| dead-man alert / last-good cache / cost cap / digest / interpolate | 均为真实运维与数据处理概念，用法准确 |
| 阈值数字（±5%、≥3× 7d median、−20%/1h、≥$100k、>1.5%、>5min、4h cooldown、≥2 signals、07:00 UTC） | 公式设计参数而非事实主张，内部自洽（1h 窗口统一、7d 中位作基线、双信号即时告警与冷却/严重度重报互洽），无须外部出处 |

核查结论：五工具名与职能全部与简报核实表吻合，无拿不准的职能描述需要删词；全文无编造 API 路径、无参数名、无具体价格数字、无收益承诺、无价格预测、无营销腔。

## 对抗自检（自写 3 条对照，按评委 5 条权重两两判定）

三条对照均为门检有效文本（≤600 字符），由本会话自写：

- **弱对照**（无名数据源泛泛而谈，208 字符）：「Every day, check Solana prices and news from some data APIs. Look for big moves and interesting tokens, then send alerts to your group when something important happens. Review the results and repeat tomorrow.」
- **中对照**（有点名无阈值，251 字符）：「Daily: pull Helius transactions, Birdeye prices, DexScreener pairs, Jupiter quotes and Pyth oracle prices. Clean the data, score tokens by momentum and volume, and send Telegram alerts for the strongest signals. Handle errors and retry when APIs fail.」
- **强对照**（点名+阈值但无去重/失败处理，366 字符）：「Daily 07:00 UTC: 1) Ingest Helius RPC/webhooks (txs, whales), Birdeye (price/liquidity/OHLCV), DexScreener (pair volume), Jupiter (quote/slippage), Pyth (oracle+confidence). 2) Clean stale or missing feeds. 3) Score: 1h move ±5%, volume ≥3× 7d median, liquidity −20%/1h, whale ≥$100k, Pyth-vs-market >1.5%. 4) Alert on Telegram when ≥2 signals fire; digest the rest.」

逐条胜负表（终稿 vs 各对照，✓=终稿胜，＝=平）：

| 权重 | vs 弱 | vs 中 | vs 强 | 判定依据 |
|---|---|---|---|---|
| 1 有序步骤的实用工作流公式 | ✓ | ✓ | ✓（微胜） | 终稿五步编号+"in order"；弱对照为无结构散文，中对照动作无编号边界；强对照四步编号但缺 Survive 步，公式只覆盖"跑一次"而非"能天天跑"，终稿步骤完整性更强 |
| 2 工具点名+各自贡献 | ✓ | ✓ | ＝ | 终稿五工具+括号职能；弱对照"some data APIs"无名无法照建；中对照职能含糊（未写 webhooks/confidence/slippage）；强对照与终稿同五工具同职能括号，此条打平 |
| 3 每日闭环有序 | ✓ | ✓ | ✓（微胜） | 终稿 07:00 UTC+五阈值触发+≥2/1 双分支；弱对照无时点无触发条件（"something important"不可执行），中对照无时点无阈值无分支；强对照闭环基本完整，但 Clean 步未定义陈旧标准与缺口处置，终稿以 >5min 丢弃+标记缺口+绝不静默插值补齐断点 |
| 4 告警设计（阈值/路由/抑制） | ✓ | ✓ | ✓（决定性） | 终稿五阈值+双路由+去重键+4h 冷却+严重度重报；弱/中对照无阈值无抑制必刷屏；强对照有阈值与双路由但无去重/冷却/重报条件，同一信号每小时重触发会反复轰炸，终稿以 mint+signal+hour+冷却+严重度上升才重报封死该失效模式 |
| 5 真实世界行为（限流/成本/缺失/重试/大声失败） | ✓ | ✓ | ✓（决定性） | 终稿 429 退避+last-good 缓存+成本上限+dead-man+fail loudly；弱对照零失败处理，中对照仅"Handle errors and retry"一句空话；强对照完全无失败处理（429 无退避、宕机无兜底、漏跑无人知），终稿第 5 步逐项覆盖 |

结论：终稿对弱、中对照五条全胜；对强对照四胜一平（第 4、5 条决定性胜，第 2 条平）。**终稿胜强对照**，对抗自检通过。终稿比强对照多 214 字符，全部为实质内容（去重/冷却/重报 + Survive 步 + Clean 处置细化），非长度堆砌——评委简报明示长度本身不加分，胜负来自第 4、5 条的内容覆盖。注意：这是本地自检口径，不等于盲评结果（第 18 条：不拿自建对照乐观估分）；名次估算见下，须带误差与前提理解。

## 名次估算（带不确定性，非承诺）

按任务给定的全场约 1,829 条、付 10 名（前 10 约占 0.55%）口径，盲评为两两对比双序、无平局，评委为量化研究员人设（看公式能否活过一周真实 Solana 数据，不看唬人）。估算：**名次区间约 #15–#250，中枢约 #60–#120；进入付费区（前 10）的概率约 8–18%**。依据：$2 公式场多数条目为泛泛模板（无名数据源、无阈值、无抑制设计），终稿五条权重全覆盖且阈值/去重/失败处理具体，两两对比中对泛泛条目应稳定胜出；风险在于场内若存在一批同等工程化的条目（同点名同阈值同去重），终稿对它们的优势只剩 Clean 处置细化、严重度重报、dead-man 与成本上限等细节，胜负接近抛硬币。不确定性来源：1,829 条中工程化条目的真实占比未知、两两对阵抽签运气、评委对阈值合理性（如鲸鱼 ≥$100k、预言机偏离 >1.5%）的主观判断。本地对抗自检只证明权重覆盖完整，不等于盲评名次；R1（今日 16:05 CST）出分后按上下 5 条差距再校准 V2 决策。

## 文件清单

- `main.py` — 入口程序，写出 entry.txt（两次真实写入著述：write 首版 + edit 补自检与读回校验）
- `README.md` — 三个 live 徽章 + 比赛链接
- `LICENSE` — MIT
- `VERIFICATION.md` — 本文件

**未提交、等 LI 确认。已交 0/6，R1 2026-12-08 16:05 CST，截止 2026-12-09 08:05 CST。**
