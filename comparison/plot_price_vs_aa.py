from matplotlib import font_manager as fm
import matplotlib.pyplot as plt
import numpy as np
from adjustText import adjust_text

fm.fontManager.addfont("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc")
plt.rcParams["font.family"] = ["Noto Sans CJK SC", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

# 模型: (综合价格 $/M tokens, AA Intelligence Index v5.1.1 分数)
# 价格口径：64K/256K prompt 各 50%，缓存保留 30 分钟（见 README）。
data = {
    "GPT-6.3 Astra": (30, 61.5),
    "GPT-6.2 Sol": (7.5, 53.8),
    "Claude Fable 5.2": (32, 61.9),
    "Claude Opus 5.6": (18, 65.2),
    "Gemini 4 Neon": (7.5, 59.4),
    "Gemini 4 Helium": (3.75, 55.3),
    "Grok 4.7": (18.9, 34.4),
    "GLM-5.4": (7.04, 37.2),
    "MiniMax M4": (2.11, 43.4),
    "Kimi K3.1 Pro": (11, 43.2),
    "MiMo v2.6 Pro": (0.594, 27.5),
    "GLM-5.3-Flash": (0.8, 25.9),
    "DeepSeek V4.1 Flash 1214": (0.405, 39.6),
    "Qwen3.8-Flash-Next": (0.517, None),
    "Qwen4-35B-A3B": (0.276, 24.0),
    "Nanbeige4.3-33B": (None, None),
}

missing = [model for model, (cost, score) in data.items() if cost is None or score is None]
if missing:
    print("缺少标准综合价格或 AA v5.1.1 指数，不参与拟合与绘图:", missing)
models = [model for model in data if model not in missing]
price = np.array([data[m][0] for m in models])
aa = np.array([data[m][1] for m in models], dtype=float)

# Pareto 前沿：不存在其他模型同时满足 价格<=本模型 且 AA>=本模型（严格优于至少一项）
pareto = []
for i, m in enumerate(models):
    dominated = any(
        (price[j] <= price[i]) and (aa[j] >= aa[i]) and (price[j] < price[i] or aa[j] > aa[i])
        for j in range(len(models)) if j != i
    )
    if not dominated:
        pareto.append(i)
pareto.sort(key=lambda i: price[i])
print("Pareto 前沿:", [models[i] for i in pareto])

# 拟合 AA = a + b * ln(price)，仅用 Pareto 点
b, a = np.polyfit(np.log(price[pareto]), aa[pareto], 1)
pred = a + b * np.log(price[pareto])
ss_res = np.sum((aa[pareto] - pred) ** 2)
ss_tot = np.sum((aa[pareto] - aa[pareto].mean()) ** 2)
r2 = 1 - ss_res / ss_tot
print(f"拟合: AA = {a:.4f} + {b:.4f} * ln(price), R² = {r2:.3f}")

raw_value = aa / (a + b * np.log(price))
normalization = 1 / raw_value.max()
print(f"性价比归一化系数: {normalization:.4%}")
for i, model in enumerate(models):
    marker = " (Pareto)" if i in pareto else ""
    print(f"{model}: {raw_value[i] * normalization:.1%}{marker}")

fig, ax = plt.subplots(figsize=(11, 7.5))
ax.set_xscale("log")

x_line = np.logspace(np.log10(price.min() * 0.7), np.log10(price.max() * 1.4), 200)
ax.plot(x_line, a + b * np.log(x_line), "--", color="crimson",
        label=f"Pareto 拟合: AA = {a:.1f} + {b:.2f}·ln(P)  (R² = {r2:.3f})")

mask = np.ones(len(models), dtype=bool)
mask[pareto] = False
# 为密集的散点预留独立引线，使用较小的点区分最靠近的两个模型。
label_positions = {
    "GPT-6.3 Astra": ((-18, -32), "right"),
    "Claude Fable 5.2": ((65, 17), "right"),
    "Qwen3.8-Flash-Next": ((0, -27), "center"),
}
marker_sizes = np.array([20 if m in label_positions else 55 for m in models])
ax.scatter(price[mask], aa[mask], s=marker_sizes[mask],
           color="steelblue", zorder=3, label="非 Pareto 模型")
ax.scatter(price[pareto], aa[pareto], s=[25 if models[i] in label_positions else 85 for i in pareto],
           color="crimson", zorder=4, label="Pareto 前沿模型")

# 其余标注自动避让散点、图例和固定标注。
texts = [
    ax.annotate(m, (price[i], aa[i]), fontsize=8.5,
                bbox=dict(facecolor="white", edgecolor="none", pad=0.5),
                color="crimson" if i in pareto else "dimgray")
    for i, m in enumerate(models) if m not in label_positions
]
fixed_labels = []
for model, (offset, alignment) in label_positions.items():
    if model in models:
        on_frontier = models.index(model) in pareto
        label = ax.annotate(model, data[model], xytext=offset, textcoords="offset points",
                            ha=alignment, va="center", fontsize=8.5,
                            color="crimson" if on_frontier else "dimgray",
                            arrowprops=dict(arrowstyle="-", color="crimson" if on_frontier else "steelblue", lw=0.8,
                                            shrinkA=4, shrinkB=3),
                            zorder=5)
        fixed_labels.append(label)
ax.set_xlabel("综合价格 ($ / M tokens，对数轴)")
ax.set_ylabel("AA 指数（v5.1.1）")
ax.set_title("模型性价比：AA 指数 v5.1.1 vs 综合价格")
ax.grid(True, which="both", alpha=0.25)
leg = ax.legend(loc="upper left", fontsize=9)
leg.set_zorder(10)
fig.tight_layout()
adjust_text(texts, x=price, y=aa, ax=ax, expand=(1.3, 1.5), objects=[leg, *fixed_labels])
fig.savefig("price_vs_aa.png", dpi=150)
print("已保存 price_vs_aa.png")
