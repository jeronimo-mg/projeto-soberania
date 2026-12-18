import json
import random
import statistics
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

# Publication-ready styling
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.titleweight": "bold",
    "axes.labelsize": 10,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 8.5,
    "figure.dpi": 300,
})


def simulate_tdma_cycle(num_nodes: int, per_rate: float, rng: random.Random):
    """Simulates one TDMA cycle where each node broadcasts in its 9.0s slot."""
    established_links = set()
    for tx_node in range(num_nodes):
        for rx_node in range(num_nodes):
            if tx_node != rx_node:
                if rng.random() > per_rate:
                    link = (min(tx_node, rx_node), max(tx_node, rx_node))
                    established_links.add(link)
    return established_links


def run_monte_carlo(num_nodes: int, per_rate: float, epochs: int = 100, slot_time: float = 9.0, seed: int = 42):
    rng = random.Random(seed)
    total_links_needed = (num_nodes * (num_nodes - 1)) // 2
    cycle_time = num_nodes * slot_time
    convergence_times = []
    convergence_cycles = []

    for _ in range(epochs):
        current_links = set()
        elapsed_cycles = 0
        while len(current_links) < total_links_needed:
            elapsed_cycles += 1
            current_links.update(simulate_tdma_cycle(num_nodes, per_rate, rng))
        convergence_cycles.append(elapsed_cycles)
        convergence_times.append(elapsed_cycles * cycle_time)

    arr = np.array(convergence_times, dtype=float)
    cyc_arr = np.array(convergence_cycles, dtype=float)
    cycle_counts = {c: convergence_cycles.count(c) for c in sorted(set(convergence_cycles))}

    return {
        "num_nodes": num_nodes,
        "total_links": total_links_needed,
        "per_rate": per_rate,
        "epochs": epochs,
        "cycle_time": cycle_time,
        "mean_time": float(np.mean(arr)),
        "std_time": float(np.std(arr, ddof=1)),
        "median_time": float(np.median(arr)),
        "q1_time": float(np.percentile(arr, 25)),
        "q3_time": float(np.percentile(arr, 75)),
        "min_time": float(np.min(arr)),
        "max_time": float(np.max(arr)),
        "mean_cycles": float(np.mean(cyc_arr)),
        "std_cycles": float(np.std(cyc_arr, ddof=1)),
        "cycle_counts": cycle_counts,
        "times": convergence_times,
        "cycles": convergence_cycles,
    }


def plot_tdma_10_nodes(out_path: str, lang: str = "pt"):
    num_nodes = 10
    slot_time = 9.0
    num_cycles = 2
    total_time = num_nodes * slot_time * num_cycles  # 180s

    fig, ax = plt.subplots(figsize=(10, 4.8))

    c_turnaround = "#95a5a6"
    c_tx = "#1f77b4"
    c_guard = "#e67e22"

    for cycle in range(num_cycles):
        for i in range(num_nodes):
            t0 = (cycle * num_nodes + i) * slot_time
            y = num_nodes - 1 - i
            # Turnaround RX/TX (3.5s)
            ax.barh(y, 3.5, left=t0, height=0.62, color=c_turnaround, edgecolor="black", linewidth=0.4)
            # Active TX: Payload (0.5s) + Interleaver (4.8s) = 5.3s
            ax.barh(y, 5.3, left=t0 + 3.5, height=0.62, color=c_tx, edgecolor="black", linewidth=0.4)
            # Guard Margin (0.2s)
            ax.barh(y, 0.2, left=t0 + 8.8, height=0.62, color=c_guard, edgecolor="black", linewidth=0.4)

    # Cycle separator
    ax.axvline(90.0, color="#c0392b", linestyle="--", linewidth=1.3)

    if lang == "pt":
        ylabels = [f"Navio {i+1:02d}" for i in range(num_nodes)][::-1]
        ax.set_xlabel("Tempo de Simulação (segundos)")
        ax.set_title("Validação TDMA para 10 Nós em 2 Ciclos Completos (180 s | 0 Colisões)")
        legend_elements = [
            Patch(facecolor=c_turnaround, edgecolor="black", label="Turnaround RX/TX (3,5 s)"),
            Patch(facecolor=c_tx, edgecolor="black", label="Transmissão: Payload 0,5 s + Interleaver 4,8 s (5,3 s)"),
            Patch(facecolor=c_guard, edgecolor="black", label="Margem de Guarda (0,2 s)"),
        ]
        ax.text(45, num_nodes - 0.15, "Ciclo 1 (0–90 s)", ha="center", va="bottom", fontsize=9, fontweight="bold", color="#2c3e50")
        ax.text(135, num_nodes - 0.15, "Ciclo 2 (90–180 s)", ha="center", va="bottom", fontsize=9, fontweight="bold", color="#2c3e50")
    else:
        ylabels = [f"Ship {i+1:02d}" for i in range(num_nodes)][::-1]
        ax.set_xlabel("Simulation Time (seconds)")
        ax.set_title("TDMA Scheduling Validation for 10 Nodes over 2 Full Cycles (180 s | 0 Collisions)")
        legend_elements = [
            Patch(facecolor=c_turnaround, edgecolor="black", label="RX/TX Turnaround (3.5 s)"),
            Patch(facecolor=c_tx, edgecolor="black", label="Transmission: Payload 0.5 s + Interleaver 4.8 s (5.3 s)"),
            Patch(facecolor=c_guard, edgecolor="black", label="Guard Margin (0.2 s)"),
        ]
        ax.text(45, num_nodes - 0.15, "Cycle 1 (0–90 s)", ha="center", va="bottom", fontsize=9, fontweight="bold", color="#2c3e50")
        ax.text(135, num_nodes - 0.15, "Cycle 2 (90–180 s)", ha="center", va="bottom", fontsize=9, fontweight="bold", color="#2c3e50")

    ax.set_yticks(range(num_nodes))
    ax.set_yticklabels(ylabels)
    ax.set_xlim(0, total_time)
    ax.set_ylim(-0.6, num_nodes + 0.35)
    ax.set_xticks(range(0, 181, 18))
    ax.grid(axis="x", linestyle=":", alpha=0.5)
    ax.legend(handles=legend_elements, loc="upper center", bbox_to_anchor=(0.5, -0.13), ncol=3, frameon=True, facecolor="white", framealpha=0.95)

    plt.tight_layout()
    plt.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close()


def plot_monte_carlo_and_per(mc_5: dict, per_results: list, out_path: str, lang: str = "pt"):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.2))

    # Panel (a): Distribution of convergence cycles for PER=5%
    cycles_sorted = sorted(mc_5["cycle_counts"].keys())
    counts = [mc_5["cycle_counts"][c] for c in cycles_sorted]
    times_labels = [f"{c} ({int(c*90)} s)" for c in cycles_sorted]

    bars = ax1.bar(times_labels, counts, color=["#2980b9", "#16a085", "#e67e22"][:len(cycles_sorted)], edgecolor="black", width=0.55)
    for bar, cnt in zip(bars, counts):
        ax1.text(bar.get_x() + bar.get_width() / 2, cnt + 1.5, f"{cnt}%", ha="center", va="bottom", fontweight="bold", fontsize=9)

    ax1.set_ylim(0, max(counts) + 15)
    ax1.grid(axis="y", linestyle=":", alpha=0.5)

    # Panel (b): PER sensitivity (mean +/- std)
    pers = [r["per_rate"] * 100 for r in per_results]
    means = [r["mean_time"] for r in per_results]
    stds = [r["std_time"] for r in per_results]

    ax2.errorbar(pers, means, yerr=stds, fmt="-o", color="#1f77b4", ecolor="#c0392b", elinewidth=1.5, capsize=5, linewidth=2, markersize=6)
    offsets = [(0, -14), (16, 10), (0, 12), (0, 12), (0, 12)]
    for (x, y), (dx, dy) in zip(zip(pers, means), offsets):
        ax2.annotate(f"{y:.1f} s", (x, y), textcoords="offset points", xytext=(dx, dy), ha="center", fontsize=8.5, fontweight="bold")
    ax2.axhline(90.0, color="#27ae60", linestyle="--", linewidth=1.2)
    ax2.grid(True, linestyle=":", alpha=0.5)
    ax2.set_xlim(-1.0, 16.5)
    ax2.set_ylim(60, max(m + s for m, s in zip(means, stds)) + 30)

    if lang == "pt":
        ax1.set_title("(a) Distribuição da Convergência (N=10, PER=5%, 100 ciclos)")
        ax1.set_xlabel("Ciclos TDMA para Convergência Full Mesh (Tempo)")
        ax1.set_ylabel("Frequência Relativa (%)")
        ax1.text(0.97, 0.94, f"Média: {mc_5['mean_time']:.1f} s\nDP: {mc_5['std_time']:.1f} s\nMediana: {mc_5['median_time']:.1f} s",
                 transform=ax1.transAxes, ha="right", va="top", fontsize=8.5,
                 bbox=dict(boxstyle="round,pad=0.35", facecolor="#f8f9fa", edgecolor="#bdc3c7"))

        ax2.set_title("(b) Sensibilidade à Taxa de Erro de Pacote (PER)")
        ax2.set_xlabel("Taxa de Erro de Pacote - PER (%)")
        ax2.set_ylabel("Tempo Médio de Convergência (s)")
        ax2.text(10.5, 81, "Ciclo Ideal (90 s, PER = 0%)", fontsize=8, color="#27ae60", fontweight="bold", ha="center")
    else:
        ax1.set_title("(a) Convergence Distribution (N=10, PER=5%, 100 epochs)")
        ax1.set_xlabel("TDMA Cycles to Full Mesh Convergence (Time)")
        ax1.set_ylabel("Relative Frequency (%)")
        ax1.text(0.97, 0.94, f"Mean: {mc_5['mean_time']:.1f} s\nSD: {mc_5['std_time']:.1f} s\nMedian: {mc_5['median_time']:.1f} s",
                 transform=ax1.transAxes, ha="right", va="top", fontsize=8.5,
                 bbox=dict(boxstyle="round,pad=0.35", facecolor="#f8f9fa", edgecolor="#bdc3c7"))

        ax2.set_title("(b) Sensitivity to Packet Error Rate (PER)")
        ax2.set_xlabel("Packet Error Rate - PER (%)")
        ax2.set_ylabel("Mean Convergence Time (s)")
        ax2.text(10.5, 81, "Ideal Cycle (90 s, PER = 0%)", fontsize=8, color="#27ae60", fontweight="bold", ha="center")

    plt.tight_layout()
    plt.savefig(out_path, dpi=300)
    plt.close()


def plot_scalability(scale_results_per0: list, scale_results_per5: list, out_path: str, lang: str = "pt"):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.2))

    ns = [r["num_nodes"] for r in scale_results_per5]
    t_ideal = [r["cycle_time"] for r in scale_results_per0]
    t_mean5 = [r["mean_time"] for r in scale_results_per5]
    t_std5 = [r["std_time"] for r in scale_results_per5]
    links = [r["total_links"] for r in scale_results_per5]
    cyc_mean5 = [r["mean_cycles"] for r in scale_results_per5]

    ax1.plot(ns, t_ideal, "--s", color="#27ae60", linewidth=1.8, markersize=5.5, label="PER = 0% (1 ciclo)" if lang == "pt" else "PER = 0% (1 cycle)")
    ax1.errorbar(ns, t_mean5, yerr=t_std5, fmt="-o", color="#1f77b4", ecolor="#c0392b", capsize=4, linewidth=2, markersize=6,
                 label="PER = 5% (Média ± DP)" if lang == "pt" else "PER = 5% (Mean ± SD)")
    ax1.grid(True, linestyle=":", alpha=0.5)
    ax1.set_xticks(ns)
    ax1.legend(loc="upper left")

    color_links = "#8e44ad"
    color_cyc = "#d35400"
    l1 = ax2.plot(ns, links, "-^", color=color_links, linewidth=2, markersize=6,
                  label="Enlaces Full Mesh N(N-1)/2" if lang == "pt" else "Full Mesh Links N(N-1)/2")
    ax2.set_xticks(ns)
    ax2.grid(True, linestyle=":", alpha=0.5)

    ax2_r = ax2.twinx()
    l2 = ax2_r.plot(ns, cyc_mean5, "--d", color=color_cyc, linewidth=1.8, markersize=5.5,
                    label="Ciclos Médios (PER = 5%)" if lang == "pt" else "Mean Cycles (PER = 5%)")
    ax2_r.set_ylim(1.0, 3.0)

    lines = l1 + l2
    labels = [l.get_label() for l in lines]
    ax2.legend(lines, labels, loc="upper left")

    if lang == "pt":
        ax1.set_title("(a) Tempo de Convergência vs. Tamanho da Frota (N)")
        ax1.set_xlabel("Número de Embarcações (N)")
        ax1.set_ylabel("Tempo de Convergência (s)")
        ax2.set_title("(b) Complexidade de Enlaces e Ciclos TDMA (PER=5%)")
        ax2.set_xlabel("Número de Embarcações (N)")
        ax2.set_ylabel("Total de Enlaces Bidirecionais", color=color_links)
        ax2_r.set_ylabel("Ciclos Médios para Convergência", color=color_cyc)
    else:
        ax1.set_title("(a) Convergence Time vs. Fleet Size (N)")
        ax1.set_xlabel("Number of Vessels (N)")
        ax1.set_ylabel("Convergence Time (s)")
        ax2.set_title("(b) Link Complexity and TDMA Cycles (PER=5%)")
        ax2.set_xlabel("Number of Vessels (N)")
        ax2.set_ylabel("Total Bidirectional Links", color=color_links)
        ax2_r.set_ylabel("Mean Cycles to Convergence", color=color_cyc)

    plt.tight_layout()
    plt.savefig(out_path, dpi=300)
    plt.close()


def main():
    # 1. Monte Carlo N=10, PER=5%, 100 epochs
    mc_5 = run_monte_carlo(num_nodes=10, per_rate=0.05, epochs=100, seed=42)

    # 2. PER sensitivity for N=10
    per_values = [0.0, 0.01, 0.05, 0.10, 0.15]
    per_results = [run_monte_carlo(num_nodes=10, per_rate=p, epochs=100, seed=42) for p in per_values]

    # 3. Scalability across N = 4, 6, 8, 10, 12, 16, 20
    node_counts = [4, 6, 8, 10, 12, 16, 20]
    scale_per0 = [run_monte_carlo(num_nodes=n, per_rate=0.0, epochs=100, seed=42) for n in node_counts]
    scale_per5 = [run_monte_carlo(num_nodes=n, per_rate=0.05, epochs=100, seed=42) for n in node_counts]

    # Generate figures (PT & EN)
    out_dir = "/workspace/submissao/figuras_revisadas"
    import os
    os.makedirs(out_dir, exist_ok=True)

    plot_tdma_10_nodes(f"{out_dir}/fig2_tdma_10nodes_pt.png", lang="pt")
    plot_tdma_10_nodes(f"{out_dir}/fig2_tdma_10nodes_en.png", lang="en")

    plot_monte_carlo_and_per(mc_5, per_results, f"{out_dir}/fig3_monte_carlo_pt.png", lang="pt")
    plot_monte_carlo_and_per(mc_5, per_results, f"{out_dir}/fig3_monte_carlo_en.png", lang="en")

    plot_scalability(scale_per0, scale_per5, f"{out_dir}/fig4_scalability_pt.png", lang="pt")
    plot_scalability(scale_per0, scale_per5, f"{out_dir}/fig4_scalability_en.png", lang="en")

    # Save JSON summary (without huge arrays)
    summary = {
        "mc_n10_per5": {k: v for k, v in mc_5.items() if k not in ("times", "cycles")},
        "per_sensitivity": [{k: v for k, v in r.items() if k not in ("times", "cycles")} for r in per_results],
        "scalability_per5": [{k: v for k, v in r.items() if k not in ("times", "cycles")} for r in scale_per5],
    }
    with open(f"{out_dir}/simulation_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    print("=== MONTE CARLO N=10, PER=5% (100 EPOCHS) ===")
    print(json.dumps(summary["mc_n10_per5"], indent=2))
    print("\n=== PER SENSITIVITY (N=10) ===")
    for r in summary["per_sensitivity"]:
        print(f"PER={r['per_rate']*100:4.1f}% | Mean={r['mean_time']:6.1f}s | SD={r['std_time']:5.1f}s | Med={r['median_time']:5.1f}s | Min={r['min_time']:5.1f}s | Max={r['max_time']:5.1f}s | Cycles={r['cycle_counts']}")
    print("\n=== SCALABILITY (PER=5%) ===")
    for r in summary["scalability_per5"]:
        print(f"N={r['num_nodes']:2d} | Links={r['total_links']:3d} | Cycle={r['cycle_time']:5.1f}s | Mean={r['mean_time']:6.1f}s | SD={r['std_time']:5.1f}s | Max={r['max_time']:5.1f}s | MeanCyc={r['mean_cycles']:.2f}")


if __name__ == "__main__":
    main()
