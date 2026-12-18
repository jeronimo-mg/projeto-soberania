import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.utils import get_column_letter

from run_rebuttal_simulations import run_monte_carlo


def style_header(ws, row_idx, num_cols):
    fill = PatternFill("solid", fgColor="1F4E78")
    font = Font(bold=True, color="FFFFFF", size=10)
    align = Alignment(horizontal="center", vertical="center", wrap_text=True)
    thin = Side(style="thin", color="BFBFBF")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    for c in range(1, num_cols + 1):
        cell = ws.cell(row=row_idx, column=c)
        cell.fill = fill
        cell.font = font
        cell.alignment = align
        cell.border = border


def style_body(ws, start_row, end_row, num_cols):
    align = Alignment(horizontal="center", vertical="center")
    thin = Side(style="thin", color="D9D9D9")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    for r in range(start_row, end_row + 1):
        for c in range(1, num_cols + 1):
            cell = ws.cell(row=r, column=c)
            cell.alignment = align
            cell.border = border


def build_excel(out_path: str):
    wb = openpyxl.Workbook()

    # =========================================================
    # ABA 1: Fig2_TDMA_10_Nos (Gantt em Barras Empilhadas)
    # =========================================================
    ws1 = wb.active
    ws1.title = "Fig2_TDMA_10_Nos"

    ws1["A1"] = "Figura 2 – Escalonamento TDMA para 10 Navios em 2 Ciclos Completos (180 s | 0 Colisões)"
    ws1["A1"].font = Font(bold=True, size=12, color="1F4E78")

    headers1 = [
        "Slot (Navio / Ciclo)",
        "Início do Slot (s)",
        "Turnaround RX/TX (s)",
        "Transmissão Ativa + Interleaver (s)",
        "Margem de Guarda (s)",
        "Fim do Slot (s)",
    ]
    for c, h in enumerate(headers1, 1):
        ws1.cell(row=3, column=c, value=h)
    style_header(ws1, 3, len(headers1))

    row = 4
    for cycle in range(1, 3):
        for ship in range(1, 11):
            t0 = ((cycle - 1) * 10 + (ship - 1)) * 9.0
            ws1.cell(row=row, column=1, value=f"C{cycle} - Navio {ship:02d}")
            ws1.cell(row=row, column=2, value=t0)
            ws1.cell(row=row, column=3, value=3.5)
            ws1.cell(row=row, column=4, value=5.3)
            ws1.cell(row=row, column=5, value=0.2)
            ws1.cell(row=row, column=6, value=t0 + 9.0)
            row += 1
    style_body(ws1, 4, row - 1, len(headers1))

    # Gantt-style Horizontal Stacked Bar Chart
    chart1 = BarChart()
    chart1.type = "bar"
    chart1.grouping = "stacked"
    chart1.overlap = 100
    chart1.title = "Escalonamento TDMA (10 Navios, 2 Ciclos = 180 s)"
    chart1.x_axis.title = "Slot / Navio"
    chart1.y_axis.title = "Tempo de Simulação (s)"
    chart1.y_axis.scaling.min = 0
    chart1.y_axis.scaling.max = 180

    data1 = Reference(ws1, min_col=2, min_row=3, max_col=5, max_row=23)
    cats1 = Reference(ws1, min_col=1, min_row=4, max_row=23)
    chart1.add_data(data1, titles_from_data=True)
    chart1.set_categories(cats1)
    # Make "Início do Slot (s)" transparent so it acts as Gantt offset
    chart1.series[0].graphicalProperties.noFill = True
    chart1.series[0].graphicalProperties.line.noFill = True
    chart1.series[1].graphicalProperties.solidFill = "95A5A6"
    chart1.series[2].graphicalProperties.solidFill = "1F77B4"
    chart1.series[3].graphicalProperties.solidFill = "E67E22"
    chart1.width = 22
    chart1.height = 14
    ws1.add_chart(chart1, "H3")

    for col_idx, w in enumerate([22, 16, 20, 28, 20, 16], 1):
        ws1.column_dimensions[get_column_letter(col_idx)].width = w

    # =========================================================
    # ABA 2: Fig3_MonteCarlo_PER
    # =========================================================
    ws2 = wb.create_sheet("Fig3_MonteCarlo_PER")
    ws2["A1"] = "Figura 3 – Distribuição Monte Carlo (N=10, PER=5%, 100 Ciclos) e Sensibilidade à PER"
    ws2["A1"].font = Font(bold=True, size=12, color="1F4E78")

    mc_5 = run_monte_carlo(num_nodes=10, per_rate=0.05, epochs=100, seed=42)
    per_values = [0.0, 0.01, 0.05, 0.10, 0.15]
    per_results = [run_monte_carlo(num_nodes=10, per_rate=p, epochs=100, seed=42) for p in per_values]

    # Table A: Distribution
    ws2["A3"] = "Distribuição de Convergência (N = 10, PER = 5%, 100 Épocas)"
    ws2["A3"].font = Font(bold=True, size=10)
    h2a = ["Ciclos TDMA (Tempo)", "Frequência (%)"]
    for c, h in enumerate(h2a, 1):
        ws2.cell(row=4, column=c, value=h)
    style_header(ws2, 4, 2)

    r = 5
    for cyc, cnt in sorted(mc_5["cycle_counts"].items()):
        ws2.cell(row=r, column=1, value=f"{cyc} ciclo(s) ({int(cyc*90)} s)")
        ws2.cell(row=r, column=2, value=cnt)
        r += 1
    style_body(ws2, 5, r - 1, 2)

    chart2a = BarChart()
    chart2a.type = "col"
    chart2a.title = "Distribuição da Convergência (N=10, PER=5%)"
    chart2a.x_axis.title = "Ciclos TDMA para Convergência"
    chart2a.y_axis.title = "Frequência Relativa (%)"
    chart2a.y_axis.scaling.min = 0
    chart2a.y_axis.scaling.max = 100
    data2a = Reference(ws2, min_col=2, min_row=4, max_row=r - 1)
    cats2a = Reference(ws2, min_col=1, min_row=5, max_row=r - 1)
    chart2a.add_data(data2a, titles_from_data=True)
    chart2a.set_categories(cats2a)
    chart2a.legend = None
    chart2a.width = 14
    chart2a.height = 9
    ws2.add_chart(chart2a, "A9")

    # Table B: PER Sensitivity
    ws2["D3"] = "Sensibilidade à Taxa de Erro de Pacote (PER)"
    ws2["D3"].font = Font(bold=True, size=10)
    h2b = ["PER (%)", "Média (s)", "Desvio-Padrão (s)", "Mediana (s)", "Mínimo (s)", "Máximo (s)", "Conv. 1º Ciclo (%)"]
    for c, h in enumerate(h2b, 4):
        ws2.cell(row=4, column=c, value=h)
    style_header(ws2, 4, 10)
    # Fix header styling for cols 1-3 vs 4-10 (re-style cols 1-2 clean)
    for c in range(1, 3):
        ws2.cell(row=4, column=c).fill = PatternFill("solid", fgColor="1F4E78")
    ws2.cell(row=4, column=3).fill = PatternFill(fill_type=None)
    ws2.cell(row=4, column=3).border = Border()

    r = 5
    for res in per_results:
        ws2.cell(row=r, column=4, value=round(res["per_rate"] * 100, 1))
        ws2.cell(row=r, column=5, value=round(res["mean_time"], 1))
        ws2.cell(row=r, column=6, value=round(res["std_time"], 1))
        ws2.cell(row=r, column=7, value=round(res["median_time"], 1))
        ws2.cell(row=r, column=8, value=round(res["min_time"], 1))
        ws2.cell(row=r, column=9, value=round(res["max_time"], 1))
        ws2.cell(row=r, column=10, value=res["cycle_counts"].get(1, 0))
        r += 1
    style_body(ws2, 5, r - 1, 10)
    for rr in range(5, r):
        ws2.cell(row=rr, column=3).border = Border()

    chart2b = LineChart()
    chart2b.title = "Sensibilidade à Taxa de Erro de Pacote (PER)"
    chart2b.x_axis.title = "PER (%)"
    chart2b.y_axis.title = "Tempo de Convergência (s)"
    data2b = Reference(ws2, min_col=5, min_row=4, max_col=6, max_row=9)
    cats2b = Reference(ws2, min_col=4, min_row=5, max_row=9)
    chart2b.add_data(data2b, titles_from_data=True)
    chart2b.set_categories(cats2b)
    chart2b.series[0].marker.symbol = "circle"
    chart2b.series[1].marker.symbol = "diamond"
    chart2b.width = 16
    chart2b.height = 9
    ws2.add_chart(chart2b, "D11")

    for col_idx, w in enumerate([24, 16, 4, 12, 14, 18, 14, 12, 12, 18], 1):
        ws2.column_dimensions[get_column_letter(col_idx)].width = w

    # =========================================================
    # ABA 3: Fig4_Escalabilidade
    # =========================================================
    ws3 = wb.create_sheet("Fig4_Escalabilidade")
    ws3["A1"] = "Figura 4 – Estudo de Escalabilidade da Frota (N = 4 a 20 Embarcações)"
    ws3["A1"].font = Font(bold=True, size=12, color="1F4E78")

    node_counts = [4, 6, 8, 10, 12, 16, 20]
    scale_per0 = [run_monte_carlo(num_nodes=n, per_rate=0.0, epochs=100, seed=42) for n in node_counts]
    scale_per5 = [run_monte_carlo(num_nodes=n, per_rate=0.05, epochs=100, seed=42) for n in node_counts]

    h3 = [
        "Navios (N)",
        "Enlaces Full Mesh N(N-1)/2",
        "Ciclo Ideal PER=0% (s)",
        "Média PER=5% (s)",
        "Desvio-Padrão PER=5% (s)",
        "Máximo PER=5% (s)",
        "Ciclos Médios (PER=5%)",
    ]
    for c, h in enumerate(h3, 1):
        ws3.cell(row=3, column=c, value=h)
    style_header(ws3, 3, len(h3))

    r = 4
    for r0, r5 in zip(scale_per0, scale_per5):
        ws3.cell(row=r, column=1, value=r5["num_nodes"])
        ws3.cell(row=r, column=2, value=r5["total_links"])
        ws3.cell(row=r, column=3, value=round(r0["cycle_time"], 1))
        ws3.cell(row=r, column=4, value=round(r5["mean_time"], 1))
        ws3.cell(row=r, column=5, value=round(r5["std_time"], 1))
        ws3.cell(row=r, column=6, value=round(r5["max_time"], 1))
        ws3.cell(row=r, column=7, value=round(r5["mean_cycles"], 2))
        r += 1
    style_body(ws3, 4, r - 1, len(h3))

    chart3a = LineChart()
    chart3a.title = "Tempo de Convergência vs. Tamanho da Frota (N)"
    chart3a.x_axis.title = "Número de Embarcações (N)"
    chart3a.y_axis.title = "Tempo de Convergência (s)"
    data3a = Reference(ws3, min_col=3, min_row=3, max_col=4, max_row=10)
    cats3a = Reference(ws3, min_col=1, min_row=4, max_row=10)
    chart3a.add_data(data3a, titles_from_data=True)
    chart3a.set_categories(cats3a)
    chart3a.series[0].marker.symbol = "square"
    chart3a.series[1].marker.symbol = "circle"
    chart3a.width = 16
    chart3a.height = 10
    ws3.add_chart(chart3a, "A12")

    chart3b = LineChart()
    chart3b.title = "Enlaces Full Mesh vs. Tamanho da Frota (N)"
    chart3b.x_axis.title = "Número de Embarcações (N)"
    chart3b.y_axis.title = "Total de Enlaces Bidirecionais"
    data3b = Reference(ws3, min_col=2, min_row=3, max_row=10)
    cats3b = Reference(ws3, min_col=1, min_row=4, max_row=10)
    chart3b.add_data(data3b, titles_from_data=True)
    chart3b.set_categories(cats3b)
    chart3b.series[0].marker.symbol = "triangle"
    chart3b.legend = None
    chart3b.width = 16
    chart3b.height = 10
    ws3.add_chart(chart3b, "E12")

    for col_idx, w in enumerate([14, 24, 22, 18, 22, 18, 22], 1):
        ws3.column_dimensions[get_column_letter(col_idx)].width = w

    # =========================================================
    # ABA 4: Dados_Brutos_100_Ciclos (com fórmulas nativas Excel)
    # =========================================================
    ws4 = wb.create_sheet("Dados_Brutos_100_Ciclos")
    ws4["A1"] = "Dados Brutos das 100 Épocas Monte Carlo (N=10, PER=5%, seed=42)"
    ws4["A1"].font = Font(bold=True, size=12, color="1F4E78")

    h4 = ["Época", "Ciclos Necessários", "Tempo de Convergência (s)"]
    for c, h in enumerate(h4, 1):
        ws4.cell(row=3, column=c, value=h)
    style_header(ws4, 3, 3)

    for idx, (cyc, t_conv) in enumerate(zip(mc_5["cycles"], mc_5["times"]), 1):
        rr = 3 + idx
        ws4.cell(row=rr, column=1, value=idx)
        ws4.cell(row=rr, column=2, value=cyc)
        ws4.cell(row=rr, column=3, value=t_conv)
    style_body(ws4, 4, 103, 3)

    # Summary block with live Excel formulas
    ws4["E3"] = "Resumo Estatístico (Fórmulas Excel)"
    ws4["E3"].font = Font(bold=True, size=10, color="FFFFFF")
    ws4["E3"].fill = PatternFill("solid", fgColor="1F4E78")
    ws4["F3"] = "Valor"
    ws4["F3"].font = Font(bold=True, size=10, color="FFFFFF")
    ws4["F3"].fill = PatternFill("solid", fgColor="1F4E78")

    stats_rows = [
        ("Média (s)", "=AVERAGE(C4:C103)"),
        ("Desvio-Padrão Amostral (s)", "=STDEV.S(C4:C103)"),
        ("Mediana (s)", "=MEDIAN(C4:C103)"),
        ("1º Quartil - Q1 (25%)", "=QUARTILE.INC(C4:C103,1)"),
        ("3º Quartil - Q3 (75%)", "=QUARTILE.INC(C4:C103,3)"),
        ("IQR (Q3 - Q1) (s)", "=F8-F7"),
        ("Mínimo (s)", "=MIN(C4:C103)"),
        ("Máximo (s)", "=MAX(C4:C103)"),
        ("Épocas em 1 Ciclo (90 s)", "=COUNTIF(B4:B103,1)"),
        ("Épocas em 2 Ciclos (180 s)", "=COUNTIF(B4:B103,2)"),
    ]
    for i, (label, formula) in enumerate(stats_rows, 4):
        ws4.cell(row=i, column=5, value=label)
        ws4.cell(row=i, column=6, value=formula)
        ws4.cell(row=i, column=6).number_format = "0.0" if "Épocas" not in label else "0"
    style_body(ws4, 4, 13, 6)
    for rr in range(4, 14):
        ws4.cell(row=rr, column=4).border = Border()

    for col_idx, w in enumerate([10, 20, 26, 4, 28, 16], 1):
        ws4.column_dimensions[get_column_letter(col_idx)].width = w

    wb.save(out_path)
    print(f"Saved Excel workbook: {out_path}")


if __name__ == "__main__":
    build_excel("/workspace/submissao/graficos_ntsm_v3.xlsx")
