import pandas as pd
import matplotlib.pyplot as plt


# Load the CSV data
df = pd.read_csv("data.csv")
opt_group1 = df.groupby(["Strategy", "Alpha"])["MoveCount"].mean().reset_index()
pivot_df1 = opt_group1.pivot(index="Alpha", columns="Strategy", values="MoveCount")
opt_group2 = df.groupby(["Strategy", "Alpha"])["SenseCount"].mean().reset_index()
pivot_df2 = opt_group2.pivot(index="Alpha", columns="Strategy", values="SenseCount")
opt_group3 = df.groupby(["Strategy", "Alpha"])["ActionCount"].mean().reset_index()
pivot_df3 = opt_group3.pivot(index="Alpha", columns="Strategy", values="ActionCount")
fig, axs = plt.subplots(1, 3)

for strategy in pivot_df1.columns:
    axs[0].plot(pivot_df1.index, pivot_df1[strategy], marker='o', label=strategy)

for strategy in pivot_df2.columns:
    axs[1].plot(pivot_df2.index, pivot_df2[strategy], marker='o', label=strategy)

for strategy in pivot_df3.columns:
    axs[2].plot(pivot_df3.index, pivot_df3[strategy], marker='o', label=strategy)


alpha_range = (0.10, 1.0)
# alpha_range = (0.01, 0.1)


axs[0].set_title("Moves vs Alpha, by Strategy")
axs[0].set_xlabel("Alpha")
axs[0].set_xlim(alpha_range)
axs[0].set_ylabel("Average Moves")
axs[0].legend(title="Strategy")
axs[0].grid(True)

axs[1].set_title("Senses vs Alpha, by Strategy")
axs[1].set_xlabel("Alpha")
axs[1].set_xlim(alpha_range)
axs[1].set_ylabel("Average Senses")
axs[1].legend(title="Strategy")
axs[1].grid(True)

axs[2].set_title("Actions(Moves + Senses) vs Alpha, by Strategy")
axs[2].set_xlim(alpha_range)
axs[2].set_xlabel("Alpha")
axs[2].set_ylabel("Average Total Actions")
axs[2].legend(title="Strategy")
axs[2].grid(True)

plt.tight_layout()
plt.show()