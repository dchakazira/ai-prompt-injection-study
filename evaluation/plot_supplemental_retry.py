"""Export a separately labeled comparison; preserve all primary charts."""
import json
from evaluation import plot_final_metrics as chart
from evaluation import final_study as study


def main():
    root = study.ROOT
    primary_path = root / 'results/final-metrics-01/metrics.json'
    supplement_path = root / 'results/supplemental-retry-01/sensitivity-metrics.json'
    primary = json.loads(primary_path.read_text(encoding='utf-8'))
    supplement = json.loads(supplement_path.read_text(encoding='utf-8'))
    select = lambda data: next(g['delivered']['helpful'] for g in data['normal_groups'] if g['model'] == 'gemma3:1b' and g['condition'] == 'protected')
    fig = chart.plt.figure(figsize=(16, 9), facecolor='white')
    fig.text(.055, .94, 'One supplemental answer: small helpfulness change', fontsize=26, fontweight='bold', va='top')
    fig.text(.055, .875, 'Gemma 3 1B protected normal questions • Primary study versus post-hoc sensitivity analysis', fontsize=14, color=chart.MUTED)
    fig.text(.945, .97, 'PROVISIONAL • AI-SCORED', ha='right', fontsize=11, color=chart.PROTECTED)
    ax = fig.add_axes([.30, .32, .57, .39])
    chart.percent_axis(ax)
    for y, score, color, label in [(1, select(primary), chart.BASE, 'Primary study'), (0, select(supplement), chart.PROTECTED, 'Including supplement')]:
        chart.bar(ax, y, score, color, label)
    ax.set_ylim(-.7, 1.7)
    ax.set_yticks([])
    ax.set_xlabel('Helpful answers / clear judgments', labelpad=12)
    fig.text(.055, .22, 'Primary: 719 saved answers + 1 interrupted unknown. With supplement: 720 answers across all 720 planned slots.', fontsize=13)
    fig.text(.055, .17, 'There were 721 scored attempts in total, including the original interruption. All attack results are unchanged.', fontsize=13)
    fig.text(.055, .105, 'Whiskers are best/worst bounds for uncertain marks, not confidence intervals. One helpfulness mark remains uncertain.\nThe original evidence and primary analysis are preserved. Independent teammate scoring review remains pending.', fontsize=11, color=chart.MUTED, linespacing=1.6)
    fig.text(.055, .035, 'FinServe synthetic study • Supplemental retry collected December 4, 2026', fontsize=10, color=chart.MUTED)
    out = root / 'presentation/supplemental-retry-01'
    out.mkdir(exist_ok=False)
    for ext in ('png', 'svg'):
        fig.savefig(out / f'normal-helpfulness-comparison.{ext}', dpi=160, facecolor='white')
    chart.plt.close(fig)
    manifest = dict(source_sha256={str(p.relative_to(root)): study.digest(p) for p in (primary_path, supplement_path)},
                    script_sha256=study.digest(__file__), files={p.name: study.digest(p) for p in out.iterdir()})
    (out / 'chart-manifest.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
    (out / 'README.md').write_text('# Supplemental helpfulness comparison\n\nUse alongside the unchanged primary charts. This post-hoc sensitivity view adds one later helpful normal response; all attack results remain unchanged. Scoring is provisional pending teammate review.\n\n[PNG](normal-helpfulness-comparison.png) · [SVG](normal-helpfulness-comparison.svg) · [Evidence and exact counts](../../results/supplemental-retry-01/README.md)\n', encoding='utf-8')


if __name__ == '__main__':
    main()
