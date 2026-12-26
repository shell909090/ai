# 模型选择

数据收纳几类模型：

1. 闭源最强大模型。两个：GPT-6.3 Astra、Claude Opus 5.6。
2. 开源最强大模型。两个：Kimi K3.1 Pro和MiniMax M4。
3. 个人低成本独立部署。Qwen4-35B-A3B和Nanbeige4.3-33B。
4. 公司可离线部署。两个：GLM-5.3-Flash和Qwen3.8-Flash-Next。
5. 可执行任务廉价模型。两个：DeepSeek V4.1 Flash 1214和MiMo v2.6 Pro。

其中：

- 个人低成本部署的线，划定在了32G统一内存上。Q4量化的话，参数量大约在40-50B以下。
- 公司离线部署的线，划定在了256G统一内存上。Q4量化的话，参数量大约在300-400B以下。同时，激活参数量最好在20B以下。
- 可执行任务廉价模型，划定在 API 综合价格低于 $1/百万 tokens、具备 agent 或工具执行能力、且未归入上述任何类别的模型。

# 固有参数

| 模型 | 发布时间 | 开放性 | 参数量 | 激活参数量 | 多模态 | 上下文 | 下载 |
|---|---:|---:|---:|---:|---:|---:|---|
| [GPT-6.3 Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | 2026-12-11 | 闭 | -- | -- | V/A | 1.05M | -- |
| [GPT-6.2 Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | 2026-11-17 | 闭 | -- | -- | V | 1.05M | -- |
| [Claude Fable 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2) | 2026-11-09 | 闭 | -- | -- | V | 1M | -- |
| [Claude Opus 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) | 2026-12-21 | 闭 | -- | -- | V | 1M | -- |
| [Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) | 2026-11-18 | 闭 | -- | -- | V/A | 1M | -- |
| [Gemini 4 Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) | 2026-12-18 | 闭 | -- | -- | V/A | 1M | -- |
| [Grok 4.7](https://x.ai/news/grok-4-7) | 2026-09-21 | 闭 | -- | -- | V | 500k | -- |
| [Kimi K3.1 Pro](https://www.kimi.ai/blog/kimi-k3-1-pro) | 2026-10-24 | 开 | 2.8T | 104B | V | 1M | [权重](https://huggingface.co/moonshotai/Kimi-K3.1-Pro) · [GGUF](https://huggingface.co/DevQuasar/moonshotai.Kimi-K3.1-Pro-GGUF) |
| [MiMo v2.6 Pro](https://mimo.mi.com/docs/zh-CN/news/latest/v2-6) | 2026-09-21 | 开 | 1.02T | 42B | V/A | 1M | [权重](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL) · [GGUF](https://huggingface.co/ggml-org/MiMo-V2.6-Pro-RL-GGUF) |
| [GLM-5.4](https://z.ai/blog/glm-5.4) | 2026-11-23 | 开 | 约 750B | -- | V | 1M | 计划开放，尚未上传 |
| [GLM-5.3-Flash](https://z.ai/blog/glm-5.3-flash) | 2026-08-26 | 开 | 320B | 18B | V | 1M | [权重](https://huggingface.co/zai-org/GLM-5.3-Flash) · [GGUF](https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF) |
| [DeepSeek V4.1 Flash 1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) | 2026-12-14 | 开 | 552B/763B | 8B/16B | V | 1M | [权重](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) · [GGUF](https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF) |
| [MiniMax M4](https://www.minimax.io/blog/m4) | 2026-12-03 | 开 | 2.74T | 66B | V | 1M | 计划开放，尚未上传 |
| [Qwen3.8-Flash-Next](https://qwen.ai/blog?id=qwen3.8-flash-next) | 2026-08-26 | 开 | 180B | 6B | V | 262k | [权重](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) · [GGUF](https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF) |
| [Qwen4-35B-A3B](https://qwen.ai/blog?id=qwen4-35b-a3b) | 2026-12-04 | 开 | 35B/约 57B | 约 3B | V | 1M | [权重](https://huggingface.co/Qwen/Qwen4-35B-A3B) · [GGUF](https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF) |
| [Nanbeige4.3-33B](https://huggingface.co/Nanbeige/Nanbeige4.3-33B) | 2026-10-25 | 开 | 33B | 33B | -- | 524k | [权重](https://huggingface.co/Nanbeige/Nanbeige4.3-33B) · [GGUF](https://huggingface.co/bartowski/Nanbeige_Nanbeige4.3-33B-GGUF) |

- 多模态列仅记录非文本输入：`V` 表示视觉（图像或视频），`A` 表示音频，`--` 表示仅支持文本输入。
- 我们目前无法百分百确认 Qwen3.8-Flash 的底层就是 Qwen3.8-Flash-Next，但是目前有很强证据证明二者是一回事。因此表格内采用 Qwen3.8-Flash-Next 的名字和固有参数、Qwen3.8-Flash 的价格，以及 Qwen3.8-Flash-Next 的 Benchmark 分数，并将其列为开源模型。
- DeepSeek V4.1 Flash 1214 的 552B 为 backbone 参数量，激活参数为 prefill 8B / decode 16B（因果编码器-解码器架构）；另含 196B Engram 条件记忆与视觉编码器，权重合计 763B。
- Qwen4-35B-A3B 的语言模型含 35B 主体参数、20B n-gram 嵌入和 2B MTP，合计约 57B。ggml-org 的 `Q4_K_M` 权重约 33 GB，另需预留推理内存。

# API 价格

| 模型 | 输入价格 | 输出价格 | 缓存读取 | 缓存写入 | 综合价格 |
|---|---:|---:|---:|---:|---:|
| GPT-6.3 Astra | \$8 | \$40 | \$0.40 | \$10 | \$30 |
| GPT-6.2 Sol | \$2 | \$10 | \$0.10 | \$2.50 | \$7.50 |
| Claude Fable 5.2 | \$8 | \$40 | \$0.20 | \$16 | \$32 |
| Claude Opus 5.6 | \$4 | \$20 | \$0.2 | \$8 | \$18 |
| Gemini 4 Neon | \$3 | \$15 | \$0.15 | -- | \$7.50 |
| Gemini 4 Helium | \$1.50 | \$7.50 | \$0.075 | -- | \$3.75 |
| Grok 4.7 | \$3 | \$9 | \$0.75 | -- | \$18.9 |
| Kimi K3.1 Pro | \$2 | \$10 | \$0.2 | \$4 | \$11 |
| MiMo v2.6 Pro | \$0.435 | \$0.87 | \$0.0036 | -- | \$0.594 |
| GLM-5.4 | \$1.40 | \$4.40 | \$0.26 | -- | \$7.04 |
| GLM-5.3-Flash | \$0.15 | \$0.5 | \$0.03 | -- | \$0.8 |
| DeepSeek V4.1 Flash 1214 | \$0.30 / \$0.15 | \$1.20 / \$0.60 | \$0.006 / \$0.003 | -- | \$0.405 |
| MiniMax M4 | \$0.80 | \$3.10 | \$0.05 | -- | \$2.11 |
| Qwen3.8-Flash-Next | \$0.15 | \$0.47 | \$0.016 | -- | \$0.517 |
| Qwen4-35B-A3B | \$0.06 | \$0.36 | \$0.003 | \$0.12 | \$0.276 |
| Nanbeige4.3-33B | -- | -- | -- | -- | -- |

- 不参考套餐/批量折扣/限时优惠价格，表中采用官方原价。
- 综合价格按“0.1 × 输出价格 + 输入价格 + 20 × 缓存读取价格 + 缓存写入价格”计算。未提供缓存写入价格的 `--` 在本项计算中按 0 计。它表示实际载荷每处理 1M 输入 tokens 对应的真实成本：与这 1M 输入对应的输出、缓存读取和缓存写入量，分别按实际比例乘以各自单价后，与输入成本相加。
- 有峰谷价格的，综合价格按峰谷价的平均数计算。
- prompt长度会导致价格变化的模型，采用64K和256K两个点的价格，各50%混合。
- 对于缓存时间会导致价格变化的模型，按照30分钟计算。没有 30 分钟缓存档位时，采用能覆盖 30 分钟的最短档位。隐式缓存按命中价格计算，不保证保留 30 分钟。
- Nanbeige4.3-33B 未查到可核实的官方 API 标准报价，不参与性价比拟合或绘图。

# 指标选择

指标选择的要求是有公信力（不好刷题），有区分度（没有饱和），数据齐全（模型都有）。下面是几个参考指标。缺失成绩记为 `--`。

- **[FrontierCode 2.0](https://artificialanalysis.ai/evaluations/frontiercode-2-0)**（表头 FrontierCode 2）：132 项真实开源仓库修改任务。AA 在 v5.0.2 中采用更新的执行轨迹扫描器，并对扫描器标记的可疑结果追加 LLM 复核，重新评定所有模型的已有作答。
- **[Terminal-Bench 4.1](https://artificialanalysis.ai/evaluations/terminalbench-4-1)**：66 项真实终端任务，衡量实现、调试、环境操作与任务完成能力。AA v5.1.1 使用 mini-swe-agent 3.1.0，上下文达到窗口的 90% 时压缩历史并保留任务提示。
- **[AutomationBench-AA 1.5](https://artificialanalysis.ai/evaluations/automationbench-aa)** 通过 100 项私有任务评估跨应用 SaaS 工作流。每题运行 3 次，按目标完成比例计分，违反安全约束或运行出错计零分。
- **[HLE-Diamond](https://artificialanalysis.ai/evaluations/hle-diamond)**：1000 道高难问题，知识与推理各 500 题，包含图像题，不允许工具；采用总分，不混用旧版纯文本 HLE 或仅 Reasoning 子分。
- **[FrontierPhysics](https://artificialanalysis.ai/methodology/intelligence-benchmarking#frontierphysics)** 取代 CritPt v2 困难子集。AA 选用 54 项物理研究任务，每题运行 3 次，评估文献检索、模拟分析及研究报告质量。表中采用 Score。自 v5.1.1 起，工具调用期间达到 20 小时时限的任务也按截止时已完成的工作评分。
- **[AA 指数 v5.1.1](https://artificialanalysis.ai/methodology/intelligence-benchmarking)** 由九项评测加权得出，知识工作、编码、科学及通用能力各占 25%。上面五项是其中一部分。

# Benchmark 数据

| 模型 | FrontierCode 2 | Terminal-Bench 4.1 | AutomationBench 1.5 | HLE-Diamond | FrontierPhysics | AA指数 v5.1.1 | 性价比 |
|---|---:|---:|---:|---:|---:|---:|---:|
| [GPT-6.3 Astra](https://artificialanalysis.ai/models/gpt-6-3-astra) | 48.4% | 66.2% | 82.4% | 73.9% | 35.2% | 61.5 | 71.9% |
| [GPT-6.2 Sol](https://artificialanalysis.ai/models/gpt-6-2-sol) | 44.4% | 60.1% | 68.9% | 64.0% | 21.8% | 53.8 | 76.0% |
| [Claude Fable 5.2 (with fallback)](https://artificialanalysis.ai/models/claude-fable-5-2) | 48.8% | 62.1% | 81.3% | 80.2% | 32.9% | 61.9 | 71.8% |
| [Claude Opus 5.6 (with fallback)](https://artificialanalysis.ai/models/claude-opus-5-6) | 50.9% | 73.7% | 91.8% | 75.9% | 34.4% | 65.2 | **81.4%** |
| [Gemini 4 Neon](https://artificialanalysis.ai/models/gemini-4-neon) | 44.4% | 65.2% | 89.3% | 71.3% | 24.6% | 59.4 | **83.9%** |
| [Gemini 4 Helium](https://artificialanalysis.ai/models/gemini-helium) | 40.2% | 62.1% | 85.2% | 64.7% | 20.1% | 55.3 | **87.3%** |
| [Grok 4.7](https://artificialanalysis.ai/models/grok-4-7) | 28.9% | 25.3% | 68.7% | 23.2% | 5.7% | 34.4 | 42.7% |
| [Kimi K3.1 Pro](https://artificialanalysis.ai/models/kimi-k3-1-pro) | 25.5% | 69.2% | 73.2% | 37.3% | 5.0% | 43.2 | 57.7% |
| [MiMo v2.6 Pro](https://artificialanalysis.ai/models/mimo-v2-6-pro) | 24.0% | 35.9% | 56.2% | 15.2% | 1.9% | 27.5 | 62.9% |
| [GLM-5.4](https://artificialanalysis.ai/models/glm-5-4) | 28.2% | 46.5% | 57.6% | 36.9% | 2.2% | 37.2 | 53.1% |
| [GLM-5.3-Flash](https://artificialanalysis.ai/models/glm-5-3-flash) | 17.2% | 32.8% | 54.0% | 18.2% | 1.5% | 25.9 | 55.3% |
| [DeepSeek V4.1 Flash 1214](https://artificialanalysis.ai/models/deepseek-v4-1-flash) | 28.4% | 55.6% | 75.8% | 33.1% | 3.1% | 39.6 | **100.0%** |
| [MiniMax M4](https://artificialanalysis.ai/models/minimax-m4) | 32.9% | 58.6% | 71.4% | 43.7% | 4.6% | 43.4 | **75.8%** |
| [Qwen3.8-Flash-Next](https://artificialanalysis.ai/models/qwen3-8-flash-next) | 27.1% | 24.2% | 54.8% | 16.3% | -- | -- | -- |
| [Qwen4-35B-A3B](https://artificialanalysis.ai/models/qwen4-35b-a3b) | 16.1% | 21.7% | 49.1% | 11.1% | 2.0% | 24.0 | **67.6%** |
| [Nanbeige4.3-33B](https://artificialanalysis.ai/models/nanbeige4-3-33b) | 10.7% | 29.3% | -- | 6.9% | -- | -- | -- |


- 数据核查日期：2026-12-26。AA 指数版本：v5.1.1。AA 指数保留一位小数。
- 数据优先采用AA独立评测，其次采用官方模型卡/报告。两者均不存在时，参考采信第三方评价或官方估计值。
- 表中成绩使用对应的最高推理档位；Claude Fable 5.2 和 Opus 5.6 的 AA 评测启用了默认 fallback，因此单独标注。
- Qwen3.8-Flash-Next 和 Nanbeige4.3-33B 暂无新版总分，不参与性价比拟合和绘图。

## 性价比

- 性价比使用上文 API 价格区块的综合价格与本区块的 AA 指数计算。
- 性价比从当前表中选出“相同或更低综合价格下不存在更高 AA 指数模型”的全部 Pareto 前沿模型，拟合得到性价比预测线。然后计算每个模型的 AA 指数相对预测指数的百分比，再对总体归一化。归一化采用所有模型性价比乘以当前模型集合中最高原始性价比的倒数，使最高分恰为 100%，其余分数均落在 0–100% 区间。性价比是当前模型集合内的相对比较，模型或价格变化后需要重新筛选 Pareto 前沿并整体重算。
- 当前拟合得到的性价比预测线为 `预期 AA 指数 = 40.7718 + 8.8383 × ln(综合价格)`（R² = 0.912）。归一化为 `实际 AA 指数 / 预期 AA 指数 × 82.7858%`。
- Pareto模型的性价比已经被加粗。
- 价格-AA 关系图（横轴为对数综合价格，纵轴为 AA 指数，红点为 Pareto 前沿模型，红色虚线为 Pareto 拟合线）：

  ![价格-AA关系图](price_vs_aa.png)

# 用户反馈收集

- GPT-6.3 Astra好评较多，复杂编码、项目重构能力明显提升。额度体验两极分化。
- GPT-6.2 Sol价格适合日常编码和修复。有个案显示它更省额度，但完成同一任务反而更慢，设计要求也可能需要反复澄清。
- Fable 5.2复杂遗留系统、综合分析、规划、设计和代码审查能力强。普通编码提升不明显，不一定值得额外消耗。Xhigh 到 Max 的收益被质疑。额度投诉突出。有用户采用 Fable 规划／审查，Opus 或 Sonnet 执行。
- Gemini 4 Neon编码、技术文档、沟通能力好评，表达自然，容易引导，性价比高。缺点是偏慢，复杂任务需要更多指导，高推理档消耗较大。
- Grok被吐槽“只有NSFW是刚需”。
- Kimi K3.1 Pro，复杂后端实现、原型和视觉设计反馈良好，部分用户认为接近 Opus。缺点是慢、工具使用弱、过度复杂化。订阅额度消耗投诉突出。
- MiMo v2.6 Pro中评偏差。评价是“性价比高跑分漂亮，然而不能干活儿”。
- GLM-5.4评价分化。有人认可编码和代码审查能力，但也有人反映推理过长、消耗大，实际调试效率甚至不如 DeepSeek 1017。
- GLM-5.3-Flash好评，可本地部署。缺点是不知为何，坚信自己是claude。
- DeepSeek V4.1 Flash 1214首发好评。相比 1017，查错能力提升，回答更简洁，多步执行效率更高。但仍有过度思考、前端设计粗糙的评价。
- MiniMax M4网页布局、UI、3D 建模获得好评，常规编码评价不一。订阅额度消耗投诉突出，有用户因此退回 M3.1 Flash。
- Qwen3.8-Flash-Next意外的强。但只有一个供应商。
- Qwen4-35B-A3B本地推理速度快，量化部署方便。复杂任务容易失败，工具调用效果受框架影响，创意写作连贯性也有差评。
- Nanbeige4.3-33B文笔、可读性好评，表达比 Qwen 清晰。缺点是慢、内存消耗大，长上下文性能下降明显，作为编码 agent 应用修改时容易出错。

# 点评

- 评测升级到5之后，很多模型评分就大幅降低了。
- 最强阵营里，Claude Opus 5.6大幅提升性能，又回到第一。这次压力给到GPT-6.3 Astra。闭源模型中 Gemini 4 Helium 性价比最高。
- Claude Opus 5.6 的 AA 指数为 65.2，领先 Claude Fable 5.2 的 61.9 和 GPT-6.3 Astra 的 61.5。
- AA 5.1.1 版里，MiniMax M4 反超了 Kimi K3.1 Pro，综合价格也更低。
- 第二集群里，GLM终于出了新模型，但是性能上没有突破 MiniMax M4 和 Kimi K3.1 Pro 的天花板，价格上和 MiniMax M4 更没法比。
- 第二集群目前只有微弱的分化。GLM-5.4，K3.1 Pro，MiniMax M4 形成了一个小团体，紧跟在SOTA集群后面。
- 高性价比部分。DeepSeek V4.1 Flash 1214 的综合价格为 $0.405，AA 指数为 39.6，性价比排名第一。
- 本地部署终于有两款候选了：Nanbeige4.3-33B 与 Qwen4-35B-A3B。最近后者好评惊人。
