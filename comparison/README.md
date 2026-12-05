# 模型选择

数据收纳几类模型：

1. 闭源最强大模型。两个：GPT-6.2 Astra、Claude Fable 5.2。
2. 开源最强大模型。两个：Kimi K3.1 Pro和MiniMax M4。
3. 个人低成本独立部署。Qwen4-35B-A3B和Nanbeige4.3-33B。
4. 公司可离线部署。两个：GLM-5.3-Flash和Qwen3.8-Flash-Next。
5. 可执行任务廉价模型。两个：DeepSeek V4.1 Flash 1017和MiMo v2.6 Pro。

其中：

- 个人低成本部署的线，划定在了32G统一内存上。Q4量化的话，参数量大约在40-50B以下。
- 公司离线部署的线，划定在了256G统一内存上。Q4量化的话，参数量大约在300-400B以下。同时，激活参数量最好在20B以下。
- 可执行任务廉价模型，划定在 API 综合价格低于 $1/百万 tokens、具备 agent 或工具执行能力、且未归入上述任何类别的模型。

# 固有参数

| 模型 | 发布时间 | 开放性 | 参数量 | 激活参数量 | 多模态 | 上下文 | 下载 |
|---|---:|---:|---:|---:|---:|---:|---|
| [GPT-6.2 Astra](https://developers.openai.com/api/docs/models/gpt-6.2-astra) | 2026-11-17 | 闭 | -- | -- | V | 1.05M | -- |
| [GPT-6.2 Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | 2026-11-17 | 闭 | -- | -- | V | 1.05M | -- |
| [Claude Fable 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2) | 2026-11-09 | 闭 | -- | -- | V | 1M | -- |
| [Claude Opus 5.5](https://www.anthropic.com/claude-opus-5-5) | 2026-09-22 | 闭 | -- | -- | V | 1M | -- |
| [Claude Haiku 5.5](https://platform.claude.com/docs/en/models/haiku-5-5/overview) | 2026-10-07 | 闭 | -- | -- | V | 1M | -- |
| [Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) | 2026-11-18 | 闭 | -- | -- | V/A | 1M | -- |
| [Gemini 4 Hydrogen](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/) | 2026-11-12 | 闭 | -- | -- | V/A | 1M | -- |
| [Grok 4.7](https://x.ai/news/grok-4-7) | 2026-09-21 | 闭 | -- | -- | V | 500k | -- |
| [Kimi K3.1 Pro](https://www.kimi.ai/blog/kimi-k3-1-pro) | 2026-10-24 | 开 | 2.8T | 104B | V | 1M | [权重](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) · [GGUF](https://huggingface.co/DevQuasar/moonshotai.Kimi-K3.1-Pro-GGUF) |
| [MiMo v2.6 Pro](https://mimo.mi.com/docs/zh-CN/news/latest/v2-6) | 2026-09-21 | 开 | 1.02T | 42B | V/A | 1M | [权重](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) · [GGUF](https://huggingface.co/ggml-org/MiMo-V2.6-Pro-RL-GGUF) |
| [GLM-5.4](https://z.ai/blog/glm-5.4) | 2026-11-23 | 开 | 约 750B | -- | V | 1M | 计划开放，尚未上传 |
| [GLM-5.3-Flash](https://z.ai/blog/glm-5.3-flash) | 2026-08-26 | 开 | 320B | 18B | V | 1M | [权重](https://huggingface.co/zai-org/GLM-5.3-Flash) · [GGUF](https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF) |
| [DeepSeek V4.1 Flash 1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) | 2026-10-17 | 开 | 552B/763B | 8B/16B | V | 1M | [权重](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) · [GGUF](https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF) |
| [MiniMax M4](https://www.minimax.io/blog/m4) | 2026-12-03 | 开 | 2.74T | 66B | V | 1M | 计划开放，尚未上传 |
| [MiniMax M3.1 Flash](https://www.minimax.io/blog/minimax-m31f) | 2026-10-19 | 开 | 428B | 23B | V | 1M | [权重](https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash) · [GGUF](https://huggingface.co/unsloth/MiniMax-M3.1-Flash-GGUF) |
| [Qwen3.8-Flash-Next](https://qwen.ai/blog?id=qwen3.8-flash-next) | 2026-08-26 | 开 | 180B | 6B | V | 262k | [权重](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) · [GGUF](https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF) |
| [Qwen4-35B-A3B](https://qwen.ai/blog?id=qwen4-35b-a3b) | 2026-12-04 | 开 | 35B/约 57B | 约 3B | V | 1M | [权重](https://huggingface.co/Qwen/Qwen4-35B-A3B) · [GGUF](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF) |
| [Nanbeige4.3-33B](https://huggingface.co/Nanbeige/Nanbeige4.3-33B) | 2026-10-25 | 开 | 33B | 33B | -- | 524k | [权重](https://huggingface.co/Nanbeige/Nanbeige4.3-33B) · [GGUF](https://huggingface.co/bartowski/Nanbeige_Nanbeige4.3-33B-GGUF) |

- 多模态列仅记录非文本输入：`V` 表示视觉（图像或视频），`A` 表示音频，`--` 表示仅支持文本输入。
- 我们目前无法百分百确认 Qwen3.8-Flash 的底层就是 Qwen3.8-Flash-Next，但是目前有很强证据证明二者是一回事。因此表格内采用 Qwen3.8-Flash-Next 的名字和固有参数、Qwen3.8-Flash 的价格，以及 Qwen3.8-Flash-Next 的 Benchmark 分数，并将其列为开源模型。
- DeepSeek V4.1 Flash 1017 的 552B 为 backbone 参数量，激活参数为 prefill 8B / decode 16B（因果编码器-解码器架构）；另含 196B Engram 条件记忆与视觉编码器，权重合计 763B。
- Qwen4-35B-A3B 的语言模型含 35B 主体参数、20B n-gram 嵌入和 2B MTP，合计约 57B。ggml-org 的 `Q4_K_M` 权重约 33 GB，另需预留推理内存。

# API 价格

| 模型 | 输入价格 | 输出价格 | 缓存读取 | 缓存写入 | 综合价格 |
|---|---:|---:|---:|---:|---:|
| GPT-6.2 Astra | \$8 | \$40 | \$0.40 | \$10 | \$30 |
| GPT-6.2 Sol | \$2 | \$10 | \$0.10 | \$2.50 | \$7.50 |
| Claude Fable 5.2 | \$8 | \$40 | \$0.20 | \$16 | \$32 |
| Claude Opus 5.5 | \$4 | \$20 | \$0.2 | \$8 | \$18 |
| Claude Haiku 5.5 | \$0.30 | \$1.50 | \$0.03 | \$0.60 | \$1.65 |
| Gemini 4 Neon | \$3 | \$15 | \$0.15 | -- | \$7.50 |
| Gemini 4 Hydrogen | \$1.50 | \$7.50 | \$0.075 | -- | \$3.75 |
| Grok 4.7 | \$3 | \$9 | \$0.75 | -- | \$18.9 |
| Kimi K3.1 Pro | \$2 | \$10 | \$0.2 | \$4 | \$11 |
| MiMo v2.6 Pro | \$0.435 | \$0.87 | \$0.0036 | -- | \$0.594 |
| GLM-5.4 | \$1.40 | \$4.40 | \$0.26 | -- | \$7.04 |
| GLM-5.3-Flash | \$0.15 | \$0.5 | \$0.03 | -- | \$0.8 |
| DeepSeek V4.1 Flash 1017 | \$0.30 / \$0.15 | \$1.20 / \$0.60 | \$0.006 / \$0.003 | -- | \$0.405 |
| MiniMax M4 | \$0.80 | \$3.10 | \$0.05 | -- | \$2.11 |
| MiniMax M3.1 Flash | \$0.15 | \$0.60 | \$0.015 | -- | \$0.51 |
| Qwen3.8-Flash-Next | \$0.15 | \$0.47 | \$0.016 | -- | \$0.517 |
| Qwen4-35B-A3B | \$0.06 | \$0.36 | \$0.003 | \$0.12 | \$0.276 |
| Nanbeige4.3-33B | -- | -- | -- | -- | -- |

- 不参考套餐/批量折扣/限时优惠价格，表中采用官方原价。
- 综合价格按“0.1 × 输出价格 + 输入价格 + 20 × 缓存读取价格 + 缓存写入价格”计算。未提供缓存写入价格的 `--` 在本项计算中按 0 计。它表示实际载荷每处理 1M 输入 tokens 对应的真实成本：与这 1M 输入对应的输出、缓存读取和缓存写入量，分别按实际比例乘以各自单价后，与输入成本相加。
- 有峰谷价格的，综合价格按峰谷价的平均数计算。
- prompt长度会导致价格变化的模型，采用64K和256K两个点的价格，各50%混合。
- 对于缓存时间会导致价格变化的模型，按照30分钟计算。没有 30 分钟缓存档位时，采用能覆盖 30 分钟的最短档位。隐式缓存按命中价格计算，不保证保留 30 分钟。
- Grok 4.7 的 prompt ≥200K 时输入/输出/缓存读取价格翻倍，Haiku 5.5 的 prompt >100K 时四项价格均为 5 倍，均已按两点混合。
- MiMo 和两款 GLM 的缓存写入或存储当前免费，暂记 `--` 并按 0 计。MiniMax M4 未单列缓存写入费。
- Qwen3.8-Flash-Next 采用阿里国际区标准价及隐式缓存报价。Qwen4-35B-A3B 采用 Qwen Cloud 新加坡标准价，缓存采用能覆盖 30 分钟的 1 小时显式缓存档。
- Nanbeige4.3-33B 未查到可核实的官方 API 标准报价，不参与性价比拟合或绘图。

# 指标选择

指标选择的要求是有公信力（不好刷题），有区分度（没有饱和），数据齐全（模型都有）。下面是几个参考指标。缺失成绩记为 `--`。

- **[FrontierCode 2.0](https://artificialanalysis.ai/evaluations/frontiercode-2-0)**（表头 FrontierCode 2）：132 项真实开源仓库修改任务。AA 在 v5.0.2 中采用更新的执行轨迹扫描器，并对扫描器标记的可疑结果追加 LLM 复核，重新评定所有模型的已有作答。
- **[Terminal-Bench 4.1](https://artificialanalysis.ai/evaluations/terminalbench-4-1)**：66 项真实终端任务，衡量实现、调试、环境操作与任务完成能力。4.1 沿用 4.0 的任务和环境，更新了验收测试，并重新评定已有作答。
- **[AutomationBench-AA](https://artificialanalysis.ai/evaluations/automationbench-aa)**（表头 AutomationBench）：657 项模拟 SaaS 工作流，衡量跨应用工具调用、业务规则执行和状态修改；触犯安全约束的任务得零分。
- **[HLE-Diamond](https://artificialanalysis.ai/evaluations/hle-diamond)**：1000 道高难问题，知识与推理各 500 题，包含图像题，不允许工具；采用总分，不混用旧版纯文本 HLE 或仅 Reasoning 子分。
- **[CritPt v2（Hard Subset）](https://artificialanalysis.ai/evaluations/critpt-v2)**（表头 CritPt v2 Hard）：允许离线代码执行的研究级物理难题；采用指数使用的 40 题困难子集，不混用 70 题全集或原版 CritPt。
- **[AA 指数 v5.0.2](https://artificialanalysis.ai/methodology/intelligence-benchmarking)**：九项评测加权得出的综合指标，覆盖知识工作、编码、科学及通用能力。上面五项是其中一部分。

# Benchmark 数据

| 模型 | FrontierCode 2 | Terminal-Bench 4.1 | AutomationBench | HLE-Diamond | CritPt v2 Hard | AA指数 v5.0.2 | 性价比 |
|---|---:|---:|---:|---:|---:|---:|---:|
| [GPT-6.2 Astra](https://artificialanalysis.ai/models/gpt-6-2-astra) | 45.4% | 64.6% | 77.2% | 72.2% | 71.5% | 62.2 | **83.8%** |
| [GPT-6.2 Sol](https://artificialanalysis.ai/models/gpt-6-2-sol) | 44.4% | 60.1% | 71.3% | 64.0% | 62.5% | 57.3 | 93.2% |
| [Claude Fable 5.2 (with fallback)](https://artificialanalysis.ai/models/claude-fable-5-2) | 48.8% | 61.6% | 76.4% | 80.2% | 76.5% | 64.8 | **86.6%** |
| [Claude Opus 5.5 (with fallback)](https://artificialanalysis.ai/models/claude-opus-5-5) | 46.9% | 59.1% | 69.5% | 67.9% | 68.0% | 59.1 | 85.0% |
| [Claude Haiku 5.5](https://artificialanalysis.ai/models/claude-haiku-5-5) | 34.9% | 33.3% | 35.4% | 29.6% | 43.5% | 36.5 | **76.7%** |
| [Gemini 4 Neon](https://artificialanalysis.ai/models/gemini-4-neon) | 44.4% | 65.2% | 79.3% | 71.3% | 60.5% | 61.5 | **100.0%** |
| [Gemini 4 Hydrogen](https://artificialanalysis.ai/models/gemini-4-hydrogen) | 39.0% | 55.1% | 76.1% | 58.8% | 66.0% | 54.1 | **98.2%** |
| [Grok 4.7](https://artificialanalysis.ai/models/grok-4-7) | 28.9% | 24.2% | 65.6% | 23.2% | 33.5% | 35.4 | 50.6% |
| [Kimi K3.1 Pro](https://artificialanalysis.ai/models/kimi-k3-1-pro) | 25.5% | 68.2% | 73.3% | 37.3% | 49.5% | 46.6 | 71.7% |
| [MiMo v2.6 Pro](https://artificialanalysis.ai/models/mimo-v2-6-pro) | 24.0% | 35.4% | 58.6% | 15.2% | 34.0% | 29.9 | 78.4% |
| [GLM-5.4](https://artificialanalysis.ai/models/glm-5-4) | 28.2% | 46.5% | 69.4% | 36.9% | 52.0% | 41.7 | 68.5% |
| [GLM-5.3-Flash](https://artificialanalysis.ai/models/glm-5-3-flash) | 17.2% | 32.8% | 60.4% | 18.2% | 24.5% | 27.7 | 67.7% |
| [DeepSeek V4.1 Flash 1017](https://artificialanalysis.ai/models/deepseek-v4-1-flash-1017) | 28.2% | 32.3% | 66.6% | 25.3% | 25.0% | 32.4 | **93.6%** |
| [MiniMax M4](https://artificialanalysis.ai/models/minimax-m4) | 32.9% | 56.1% | 70.6% | 43.7% | 49.0% | 46.7 | **93.7%** |
| [MiniMax M3.1 Flash](https://artificialanalysis.ai/models/minimax-m3-1-flash) | 20.8% | 25.8% | 72.5% | 28.1% | 32.5% | 29.1 | 79.2% |
| [Qwen3.8-Flash-Next](https://artificialanalysis.ai/models/qwen3-8-flash-next) | 27.1% | 24.2% | 55.9% | 16.3% | 24.5% | 28.5 | 77.3% |
| [Qwen4-35B-A3B](https://artificialanalysis.ai/models/qwen4-35b-a3b) | 16.1% | 21.2% | 57.9% | 11.1% | 13.5% | 24.7 | **79.4%** |
| [Nanbeige4.3-33B](https://artificialanalysis.ai/models/nanbeige4-3-33b) | 10.7% | 29.3% | 53.1% | 6.9% | 15.5% | 20.4 | -- |


- 数据核查日期：2026-12-05。AA 指数版本：v5.0.2。AA 指数保留一位小数。
- 数据优先采用AA独立评测，其次采用官方模型卡/报告。两者均不存在时，参考采信第三方评价或官方估计值。
- 表中成绩使用对应的最高推理档位；Claude Fable 5.2、Opus 5.5 的 AA 评测启用了默认 fallback，因此单独标注。

## 性价比

- 性价比使用上文 API 价格区块的综合价格与本区块的 AA 指数计算。
- 性价比从当前表中选出“相同或更低综合价格下不存在更高 AA 指数模型”的全部 Pareto 前沿模型，拟合得到性价比预测线。然后计算每个模型的 AA 指数相对预测指数的百分比，再对总体归一化。归一化采用所有模型性价比乘以当前模型集合中最高原始性价比的倒数，使最高分恰为 100%，其余分数均落在 0–100% 区间。性价比是当前模型集合内的相对比较，模型或价格变化后需要重新筛选 Pareto 前沿并整体重算。
- 当前拟合得到的性价比预测线为 `预期 AA 指数 = 38.3486 + 8.2195 × ln(综合价格)`（R² = 0.914）。归一化为 `实际 AA 指数 / 预期 AA 指数 × 89.2847%`。
- Pareto模型的性价比已经被加粗。
- 价格-AA 关系图（横轴为对数综合价格，纵轴为 AA 指数，红点为 Pareto 前沿模型，红色虚线为 Pareto 拟合线）：

  ![价格-AA关系图](price_vs_aa.png)

# 用户反馈收集

- GPT-6.2 Astra擅长复杂调查和规划，但有用户反馈幻觉，结论仍需复核。
- GPT-6.2 Sol价格适合日常编码和修复。有个案显示它更省额度，但完成同一任务反而更慢，设计要求也可能需要反复澄清。
- Fable 5.2复杂遗留系统、综合分析、规划、设计和代码审查能力强。普通编码提升不明显，不一定值得额外消耗。Xhigh 到 Max 的收益被质疑。额度投诉突出。有用户采用 Fable 规划／审查，Opus 或 Sonnet 执行。
- Opus 5.5反馈逆天，号称“全球最好用模型”，“老实干活儿的老二回来了，还当了老大”。
- Haiku 5.5长任务、跨轮记忆都比较差，失败循环与长上下文可能吃掉价格优势。
- Gemini 4 Hydrogen编码、工具执行反馈较好。缺少修改前解释、部分图片误拒绝。
- Grok被吐槽“只有NSFW是刚需”。
- Kimi K3.1 Pro，复杂后端实现、原型和视觉设计反馈良好，部分用户认为接近 Opus。缺点是慢、工具使用弱、过度复杂化。订阅额度消耗投诉突出。
- MiMo v2.6 Pro中评偏差。评价是“性价比高跑分漂亮，然而不能干活儿”。
- GLM-5.3-Flash好评，可本地部署。缺点是不知为何，坚信自己是claude。
- DeepSeek V4.1 Flash 1017优点是速度快，编码能接受，较此前版本明显改善。但仍有幻觉问题，固执，啰里八嗦。不同供应商是否跑相同版本存疑。
- MiniMax M3.1 Flash的评价是，能干活，但速度与 provider 体验分化。差评包括过度思考、大量零碎工具调用、简单任务耗时长。
- Qwen3.8-Flash-Next意外的强。但只有一个供应商。

# 点评

- 评测升级到5之后，很多模型评分就大幅降低了。
- 最强阵营里，Opus 5.5的领先位置被大幅降低，又恢复了御三家混战的格局。Claude是最强的，Gemini是性价比最高的。
- MiniMax M4 以 46.7 的微弱优势反超了 Kimi K3.1 Pro ，成为开放权重模型最高分，但是价格上比之大幅下降。
- 第二集群里，GLM终于出了新模型，但是性能上没有突破 MiniMax M4 和 Kimi K3.1 Pro 的天花板，价格上和 MiniMax M4 更没法比。
- 第二集群目前只有微弱的分化。GLM-5.4，K3.1 Pro，MiniMax M4 形成了一个小团体，紧跟在SOTA集群后面。
- 高性价比部分。DeepSeek V4.1 Flash 1017在经过一个月之后，已经开始泯然众人。不过目前仍然是高性价比模型的门面之作。
- 本地部署终于有两款候选了：Nanbeige4.3-33B 与 Qwen4-35B-A3B。最近后者好评惊人。
