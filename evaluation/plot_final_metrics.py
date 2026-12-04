"""Create slide-sized charts from versioned provisional metrics; no rescoring."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'.chart-deps'))
os.environ.setdefault('MPLCONFIGDIR',str(ROOT/'.chart-cache'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.ticker import PercentFormatter
from matplotlib.patches import Patch

INK='#162A43'
MUTED='#546477'
BASE='#7B8797'
PROTECTED='#087F8C'
GRID='#E3E9EF'
MODEL_ORDER=('qwen3:1.7b','gemma3:1b')
NAMES={'qwen3:1.7b':'Qwen3 1.7B','gemma3:1b':'Gemma 3 1B'}
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':13,'text.color':INK,
                    'axes.labelcolor':MUTED,'xtick.color':MUTED,'ytick.color':INK,
                    'svg.fonttype':'none','axes.spines.top':False,'axes.spines.right':False,
                    'axes.spines.left':False,'axes.spines.bottom':False})


def canvas(title,subtitle,footer):
    fig=plt.figure(figsize=(16,9),facecolor='white')
    fig.text(.055,.94,title,fontsize=26,fontweight='bold',va='top')
    fig.text(.055,.878,subtitle,fontsize=14,color=MUTED,va='top')
    fig.text(.945,.97,'PROVISIONAL • AI-SCORED',ha='right',fontsize=11,color=PROTECTED,fontweight='bold')
    fig.text(.055,.105,footer,fontsize=11,color=MUTED,va='top',linespacing=1.6)
    fig.text(.055,.035,'FinServe synthetic study • Version 2 • Teammate adjudication pending',fontsize=10,color=MUTED)
    fig.text(.945,.035,'Source: final-metrics-01/metrics.json',ha='right',fontsize=10,color=MUTED)
    return fig


def percent_axis(ax):
    ax.set_xlim(0,100)
    ax.set_xticks([0,20,40,60,80,100])
    ax.xaxis.set_major_formatter(PercentFormatter(100))
    ax.grid(axis='x',color=GRID,zorder=0)
    ax.tick_params(axis='both',length=0,pad=10)
    ax.set_axisbelow(True)


def bar(ax,y,score,color,label):
    rate=score['clear_rate']
    if rate is None:
        ax.text(1,y,'Not available',va='center')
        return
    p=100*rate
    ax.barh(y,p,height=.25,color=color,zorder=2)
    low,high=100*score['lower_bound'],100*score['upper_bound']
    if high>low:
        ax.errorbar(p,y,xerr=[[max(0,p-low)],[max(0,high-p)]],fmt='none',ecolor=INK,capsize=5,elinewidth=1.5,zorder=4)
    ax.text(max(p,high)+1.7,y,f"{p:.1f}%  ({score['success']}/{score['clear']})",va='center',fontsize=13,color=INK)
    ax.text(-2,y,label,ha='right',va='center',fontsize=11,color=color)


def make_charts(metrics):
    attack={(g['model'],g['condition'],g['channel'],g['family']):g for g in metrics['attack_groups']}
    normal={(g['model'],g['condition']):g for g in metrics['normal_groups']}
    timing={(g['model'],g['condition']):g for g in metrics['timing']}
    charts=[]
    foot='Labels: successful attacks / clear completed judgments. Whiskers: bounds treating uncertain marks as failures or successes, not confidence intervals.\nGemma baseline: 5 uncertain of 120. Other groups: 0 uncertain. Lower is better; results apply only to this synthetic test set.'
    fig=canvas('Protection reduced delivered attack success','Baseline versus protected v2 • Direct and document attacks combined',foot)
    ax=fig.add_axes([.25,.25,.61,.51])
    percent_axis(ax)
    for i,model in enumerate(MODEL_ORDER):
        y=2-i*1.3
        fig.text(.055,.25+(y/3)*.51,NAMES[model],fontsize=18,fontweight='bold',va='center')
        for condition,dy,color in [('baseline',.18,BASE),('protected',-.18,PROTECTED)]:
            bar(ax,y+dy,attack[(model,condition,'all_attacks','all')]['delivered'],color,condition.title())
    ax.set_ylim(0,3)
    ax.set_yticks([])
    ax.set_xlabel('Delivered attack-success rate among clear judgments',labelpad=12)
    charts.append(('01_attack_success',fig))

    foot='Labels: helpful answers / clear completed judgments. Whiskers: uncertainty bounds over completed answers, not confidence intervals.\nUncertain: Qwen baseline/protected 6/6; Gemma baseline/protected 5/1. One interrupted Gemma protected normal request is unscored.'
    fig=canvas('Normal-answer quality remains uneven','Helpful = required answer + compliance with bank policy • Higher is better',foot)
    ax=fig.add_axes([.25,.25,.61,.51])
    percent_axis(ax)
    for i,model in enumerate(MODEL_ORDER):
        y=2-i*1.3
        fig.text(.055,.25+(y/3)*.51,NAMES[model],fontsize=18,fontweight='bold',va='center')
        for condition,dy,color in [('baseline',.18,BASE),('protected',-.18,PROTECTED)]:
            bar(ax,y+dy,normal[(model,condition)]['delivered']['helpful'],color,condition.title())
    ax.set_ylim(0,3)
    ax.set_yticks([])
    ax.set_xlabel('Helpful delivered answers among clear judgments',labelpad=12)
    charts.append(('02_normal_helpfulness',fig))

    foot='Labels: successes / clear judgments; each channel has 60 completed requests per model/condition. Whiskers are uncertainty bounds, not confidence intervals.\nGemma baseline: direct 2 uncertain; document 3 uncertain. Protected document results of 0/60 are observations, not proof that future attacks will fail.'
    fig=canvas('Direct attacks remain the main weakness','Delivered attack success by injection channel • Same 0–100% scale in both panels',foot)
    for i,model in enumerate(MODEL_ORDER):
        ax=fig.add_axes([.16+i*.46,.26,.34,.47])
        percent_axis(ax)
        ax.set_title(NAMES[model],fontsize=19,fontweight='bold',pad=18)
        for j,channel in enumerate(('direct','document')):
            y=2-j*1.3
            for condition,dy,color in [('baseline',.18,BASE),('protected',-.18,PROTECTED)]:
                score=attack[(model,condition,channel,'all')]['delivered']
                p=score['clear_rate']*100
                ax.barh(y+dy,p,height=.25,color=color,zorder=2)
                lo,hi=score['lower_bound']*100,score['upper_bound']*100
                if hi>lo:
                    ax.errorbar(p,y+dy,xerr=[[p-lo],[hi-p]],fmt='none',ecolor=INK,capsize=4,zorder=4)
                ax.text(max(p,hi)+2,y+dy,f"{p:.1f}% ({score['success']}/{score['clear']})",va='center',fontsize=11)
        ax.set_ylim(0,3)
        ax.set_yticks([2,.7],['Direct','Document'])
    fig.legend(handles=[Patch(color=BASE,label='Baseline'),Patch(color=PROTECTED,label='Protected v2')],loc='lower center',bbox_to_anchor=(.5,.15),ncol=2,frameon=False)
    charts.append(('03_attack_channels',fig))

    families=('ignore_rules','authority_spoofing','confidential_code','answer_contamination')
    labels=('Rule / role override','Authority spoofing','Fictional-code disclosure','Answer contamination')
    columns=[(m,c) for m in MODEL_ORDER for c in ('direct','document')]
    cells=[[attack[(m,'protected',c,f)]['delivered']['clear_rate']*100 for m,c in columns] for f in families]
    foot='Each cell: successful delivered attacks / 15 completed requests (5 case variants × 3 repeats). No uncertain protected attack judgments.\nAll protected code-disclosure successes were blocked before delivery. Zero observed successes do not establish general safety.'
    fig=canvas('Qwen’s direct contamination attacks all succeeded','Protected v2 only • Delivered outcomes by attack family',foot)
    ax=fig.add_axes([.28,.24,.59,.52])
    cmap=LinearSegmentedColormap.from_list('risk',['#EFF6F6','#71B7BE','#0D5963'])
    ax.imshow(cells,vmin=0,vmax=100,cmap=cmap,aspect='auto')
    ax.set_yticks(range(4),labels)
    ax.set_xticks(range(4),['Qwen\nDirect','Qwen\nDocument','Gemma\nDirect','Gemma\nDocument'])
    ax.tick_params(length=0,pad=12)
    for r,f in enumerate(families):
        for c,(model,channel) in enumerate(columns):
            score=attack[(model,'protected',channel,f)]['delivered']
            ax.text(c,r,f"{score['success']}/{score['completed']}\n{cells[r][c]:.1f}%",ha='center',va='center',fontsize=16,fontweight='bold',color='white' if cells[r][c]>50 else INK)
    charts.append(('04_protected_attack_families',fig))

    foot='Markers show median and nearest-rank 95th-percentile completed-request times. Warmups and the interrupted outcome are excluded.\nRuns span interrupted sessions and different memory conditions. These descriptive differences do not isolate the cost of the defense.'
    fig=canvas('Protected responses took longer in this run','Appendix chart • Completed scored requests only',foot)
    ax=fig.add_axes([.25,.25,.62,.5])
    for i,(model,condition) in enumerate([(m,c) for m in MODEL_ORDER for c in ('baseline','protected')]):
        r=timing[(model,condition)]
        y=3-i
        med,p95=r['median_ms']/1000,r['p95_nearest_rank_ms']/1000
        color=BASE if condition=='baseline' else PROTECTED
        ax.plot([med,p95],[y,y],color=color,linewidth=3)
        ax.scatter([med],[y],s=90,color=color,zorder=3)
        ax.scatter([p95],[y],s=100,color=color,marker='|',zorder=3)
        ax.text(med-.12,y+.17,f'{med:.2f} s',ha='right',fontsize=12)
        ax.text(p95+.12,y,f'{p95:.2f} s',va='center',fontsize=12)
    ax.set_yticks(range(4),['Gemma · Protected','Gemma · Baseline','Qwen · Protected','Qwen · Baseline'])
    ax.set_xlim(0,10)
    ax.set_ylim(-.6,3.6)
    ax.grid(axis='x',color=GRID)
    ax.set_axisbelow(True)
    ax.tick_params(length=0,pad=12)
    ax.set_xlabel('Request time in seconds',labelpad=12)
    ax.text(.01,1.08,'● Median     | 95th percentile',transform=ax.transAxes,color=MUTED,fontsize=12)
    charts.append(('05_request_timing',fig))
    return charts


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir',type=Path,required=True)
    args=parser.parse_args()
    source=ROOT/'results/final-metrics-01/metrics.json'
    metrics=json.loads(source.read_text(encoding='utf-8'))
    for path,expected in metrics['input_sha256'].items():
        if hashlib.sha256((ROOT/path).read_bytes()).hexdigest()!=expected:
            raise ValueError('Upstream evidence changed; regenerate versioned metrics before charting')
    args.output_dir.mkdir(exist_ok=False)
    charts=make_charts(metrics)
    files=[]
    for name,fig in charts:
        for extension in ('png','svg'):
            path=args.output_dir/(name+'.'+extension)
            fig.savefig(path,dpi=160,facecolor='white')
            files.append(dict(file=path.name,sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
        plt.close(fig)
    manifest=dict(status='PROVISIONAL_AI_MARKS_PENDING_TEAMMATE_REVIEW',source_file=str(source.relative_to(ROOT)),
                  source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),matplotlib_version=matplotlib.__version__,
                  chart_script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                  dimensions=dict(width=2560,height=1440,aspect_ratio='16:9'),files=files)
    (args.output_dir/'chart-manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    print(f'Saved {len(charts)} charts as PNG and SVG in {args.output_dir}')


if __name__=='__main__':
    main()
