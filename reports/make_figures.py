"""Re-runs the notebook code and saves the figures used in the final report.
Run from the notebooks/ folder:  python ../reports/make_figures.py"""
import matplotlib
matplotlib.use("Agg")
import nbformat, os
import matplotlib.pyplot as plt
import numpy as np

nb = nbformat.read("project.ipynb", as_version=4)
ns = {"display": lambda *a, **k: None}
for c in nb.cells:
    if c.cell_type == "code":
        exec(compile(c.source, "cell", "exec"), ns)
        plt.close("all")

df, np_, pd = ns["df"], ns["np"], ns["pd"]
out = "../reports/figures"
os.makedirs(out, exist_ok=True)

# Figure 1: raw vs log for two labs
fig, axes = plt.subplots(2, 2, figsize=(7, 5))
for r, col in enumerate(["TB", "Sgot"]):
    for lab, name in [(1, "patient"), (0, "non-patient")]:
        axes[r, 0].hist(df.loc[df.y == lab, col], bins=30, alpha=0.6, label=name)
        axes[r, 1].hist(np.log1p(df.loc[df.y == lab, col]), bins=30, alpha=0.6, label=name)
    axes[r, 0].set_title(f"{col} (raw), skew {df[col].skew():.1f}")
    axes[r, 1].set_title(f"log(1+{col}), skew {np.log1p(df[col]).skew():.1f}")
axes[0, 0].legend()
plt.tight_layout(); plt.savefig(f"{out}/fig1_skew.png", dpi=200); plt.close()

# Figure 2: test metrics by model
ov = pd.DataFrame(ns["overall"]).set_index("model")
fig, ax = plt.subplots(figsize=(7, 3.2))
ov[["sensitivity", "specificity", "balanced acc.", "ROC AUC"]].plot.bar(ax=ax, rot=15)
ax.set_ylim(0, 1.05); ax.legend(fontsize=8, ncol=4, loc="upper center", bbox_to_anchor=(0.5, 1.18))
ax.set_xlabel("")
plt.tight_layout(); plt.savefig(f"{out}/fig2_models.png", dpi=200); plt.close()

# Figure 3: sensitivity by sex with bootstrap CI
ci = ns["ci"]
fig, axes = plt.subplots(1, 2, figsize=(7, 3.2), sharey=True)
for ax, met in zip(axes, ["sensitivity", "ROC AUC"]):
    for k, (model, off) in enumerate([("LogReg (log labs)", -0.12), ("Random forest", 0.12)]):
        for j, g in enumerate(["Female", "Male"]):
            row = ci[(ci.model == model) & (ci.group == g) & (ci.metric == met)].iloc[0]
            ax.errorbar(j + off, row["mean"], yerr=[[row["mean"] - row["95% CI low"]], [row["95% CI high"] - row["mean"]]],
                        fmt="o", color=f"C{k}", capsize=4, label=model if j == 0 else None)
    ax.set_xticks([0, 1], ["Female (n=35)", "Male (n=108)"]); ax.set_title(met); ax.set_ylim(0, 1)
axes[0].legend(fontsize=8)
plt.tight_layout(); plt.savefig(f"{out}/fig3_by_sex_ci.png", dpi=200); plt.close()
print("ok")
