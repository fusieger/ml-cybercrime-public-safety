"""Gera as figuras do artigo a partir dos artefatos do repositório."""
import sys, json, warnings
warnings.filterwarnings('ignore')
import pandas as pd, numpy as np, joblib
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from matplotlib.patches import FancyBboxPatch

# Uso (a partir da raiz do repositório): python src/gerar_figuras.py
from pathlib import Path
R = sys.argv[1] if len(sys.argv) > 1 else '.'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'article/figuras'
Path(OUT).mkdir(parents=True, exist_ok=True)
INK, INK2, GRID = '#191919', '#666666', '#e6e6e6'
S1, S2, NEUTRAL = '#257de0', '#f47230', '#9c9c9c'
plt.rcParams.update({
    'font.family': 'serif', 'font.serif': ['Liberation Serif', 'Times New Roman', 'Times', 'DejaVu Serif'], 'font.size': 10,
    'axes.edgecolor': INK2, 'axes.labelcolor': INK, 'xtick.color': INK2, 'ytick.color': INK2,
    'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True,
    'grid.color': GRID, 'grid.linewidth': 0.6, 'axes.axisbelow': True,
    'savefig.dpi': 300, 'savefig.bbox': 'tight', 'legend.frameon': False,
})
br = lambda dec=0: FuncFormatter(lambda v, _: f'{v:,.{dec}f}'.replace(',', 'X').replace('.', ',').replace('X', '.'))
MESES = ['jan','fev','mar','abr','mai','jun','jul','ago','set','out','nov','dez']

df = pd.read_csv(f'{R}/data/processed/modelagem/painel_municipal_mensal.csv')
df['data'] = pd.to_datetime(dict(year=df.ano, month=df.mes, day=1))

# ---------- Figura: arquitetura ----------
etapas = ['Dados\npúblicos\nSESP/ES\n+ IBGE', 'Preparação\ne grade\nespaço-\ntemporal', 'Integração\npopulacional\ne cálculo\ndas taxas',
          'Engenharia\nde carac-\nterísticas', 'Treinamento\ne avaliação\ntemporal', 'Artefatos\n(base,\nmodelo,\nfeatures)', 'Aplicação\nStreamlit']
grupos = ['Fontes', 'Notebook (Google Colab)', 'Notebook (Google Colab)', 'Notebook (Google Colab)', 'Notebook (Google Colab)', 'Repositório GitHub', 'Streamlit Community Cloud']
fig, ax = plt.subplots(figsize=(6.6, 2.1)); ax.set_axis_off(); ax.grid(False)
n = len(etapas); w, h, gap = 0.125, 0.56, (1 - 0.125*7) / 6
xs = [i*(w+gap) for i in range(n)]
for i, (x, t) in enumerate(zip(xs, etapas)):
    destaque = i in (0, 6)
    ax.add_patch(FancyBboxPatch((x, 0.24), w, h, boxstyle='round,pad=0.005,rounding_size=0.015',
                 fc='#eaf2fc' if not destaque else '#fde8dc', ec=S1 if not destaque else S2, lw=1))
    ax.text(x+w/2, 0.52, t, ha='center', va='center', fontsize=6.8, color=INK, linespacing=1.15)
    if i < n-1:
        ax.annotate('', xy=(xs[i+1]-0.002, 0.52), xytext=(x+w+0.002, 0.52),
                    arrowprops=dict(arrowstyle='-|>', color=INK2, lw=0.9, mutation_scale=7))
# faixas de ambiente
for nome, i0, i1 in [('Google Colab', 1, 4), ('GitHub', 5, 5), ('Streamlit Cloud', 6, 6), ('Fontes', 0, 0)]:
    x0, x1 = xs[i0], xs[i1]+w
    ax.plot([x0, x1], [0.17, 0.17], color=INK2, lw=0.8)
    ax.text((x0+x1)/2, 0.08, nome, ha='center', va='center', fontsize=7, color=INK2, style='italic')
ax.set_xlim(-0.01, 1.01); ax.set_ylim(0, 0.84)
fig.savefig(f'{OUT}/fig_arquitetura.png'); plt.close(fig)

# ---------- Figura: evolução mensal ----------
ev = df.groupby('data')[['total_ocorrencias','ocorrencias_web']].sum()
fig, ax = plt.subplots(figsize=(6.3, 2.9))
ax.plot(ev.index, ev.total_ocorrencias, color=S1, lw=2, marker='o', ms=3.5, label='Total de ocorrências')
ax.plot(ev.index, ev.ocorrencias_web, color=S2, lw=2, marker='o', ms=3.5, label='Ocorrências associadas ao ambiente Web')
ax.set_ylim(0, ev.total_ocorrencias.max()*1.12)
ax.yaxis.set_major_formatter(br()); ax.set_ylabel('Ocorrências por mês')
ticks = pd.date_range('2023-01-01', '2025-12-01', freq='6MS')
ax.set_xticks(ticks); ax.set_xticklabels([f'{MESES[d.month-1]}/{d.year}' for d in ticks])
ax.grid(axis='x', visible=False)
for col, c in [('total_ocorrencias', S1), ('ocorrencias_web', S2)]:
    ult = ev[col].iloc[-1]
    ax.annotate(f'{ult:,.0f}'.replace(',', '.'), (ev.index[-1], ult), xytext=(6, 0), textcoords='offset points',
                va='center', fontsize=8, color=INK)
ax.legend(loc='upper left', ncol=2, fontsize=8.5)
ax.set_xlim(ev.index[0] - pd.Timedelta(days=15), ev.index[-1] + pd.Timedelta(days=60))
fig.savefig(f'{OUT}/fig_evolucao_mensal.png'); plt.close(fig)

# ---------- Figura: previsto x observado ----------
dm = pd.get_dummies(df.drop(columns='data').dropna(subset=['taxa_lag_3','media_movel_6m']), columns=['municipio'], drop_first=True)
te = dm[dm.ano == 2025]
feats = json.load(open(f'{R}/models/features_modelo.json'))
m = joblib.load(f'{R}/models/random_forest.joblib')
res = df.loc[te.index, ['municipio','mes','taxa_100k_total','populacao']].assign(prev=m.predict(te[feats]))
fig, ax = plt.subplots(figsize=(4.2, 4.0))
lim = 340
ax.plot([0, lim], [0, lim], color=NEUTRAL, lw=1, ls='--', zorder=1)
ax.text(300, 300 - 22, 'previsto = observado', rotation=45, ha='center', va='center', fontsize=7.5, color=INK2)
ax.scatter(res.prev, res.taxa_100k_total, s=14, color=S1, alpha=0.55, edgecolor='white', linewidth=0.4, zorder=2)
nomes = {'MANTENOPOLIS': 'Mantenópolis', 'DORES DO RIO PRETO': 'Dores do Rio Preto', 'AGUIA BRANCA': 'Águia Branca', 'ICONHA': 'Iconha'}
top = res.assign(err=(res.taxa_100k_total-res.prev).abs()).sort_values('err', ascending=False).head(4)
pos = {'MANTENOPOLIS': (68, 327), 'DORES DO RIO PRETO': (6, 222), 'AGUIA BRANCA': (78, 248), 'ICONHA': (82, 200)}
for _, r in top.iterrows():
    ax.scatter(r.prev, r.taxa_100k_total, s=22, facecolor='none', edgecolor=INK, linewidth=0.9, zorder=3)
    ax.annotate(f"{nomes[r.municipio]} ({MESES[int(r.mes)-1]})", (r.prev, r.taxa_100k_total), xytext=pos[r.municipio],
                textcoords='data', fontsize=7.5, color=INK, va='center',
                arrowprops=dict(arrowstyle='-', color=INK2, lw=0.6, shrinkA=1, shrinkB=4))
ax.set_xlim(0, lim); ax.set_ylim(0, lim); ax.set_aspect('equal')
ax.set_xlabel('Taxa prevista (por 100 mil hab.)'); ax.set_ylabel('Taxa observada (por 100 mil hab.)')
fig.savefig(f'{OUT}/fig_previsto_observado.png'); plt.close(fig)

# ---------- Figura: MAE por porte ----------
res['err'] = (res.taxa_100k_total - res.prev).abs()
res['porte'] = pd.qcut(res.populacao, 4, labels=False)
g = res.groupby('porte').agg(mn=('populacao','min'), mx=('populacao','max'), mae=('err','mean'))
fmt = lambda v: f'{v/1000:.1f}'.replace('.', ',') + ' mil'
labels = [f'Q{i+1}\n{fmt(r.mn)} a {fmt(r.mx)}' for i, r in g.iterrows()]
fig, ax = plt.subplots(figsize=(5.2, 2.6))
bars = ax.bar(labels, g.mae, color=S1, width=0.55)
for b, v in zip(bars, g.mae):
    ax.text(b.get_x()+b.get_width()/2, v + 0.6, f'{v:.2f}'.replace('.', ','), ha='center', va='bottom', fontsize=8.5, color=INK)
ax.set_ylabel('MAE (taxa por 100 mil hab.)'); ax.set_ylim(0, g.mae.max()*1.18)
ax.yaxis.set_major_formatter(br()); ax.grid(axis='x', visible=False)
ax.set_xlabel('Quartil de população do município', labelpad=6)
ax.tick_params(axis='x', labelsize=8)
fig.savefig(f'{OUT}/fig_erro_porte.png'); plt.close(fig)
print(g)
