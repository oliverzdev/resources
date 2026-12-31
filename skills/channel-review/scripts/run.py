"""Compare two matched retention fractions from aggregate counts."""
import argparse
import json
from pathlib import Path
from fractions import Fraction


def label(v):
    return isinstance(v,str) and v.strip()==v and bool(v)


def compare(data):
    if not isinstance(data, dict):
        raise ValueError('Use an object with compare and rows')
    pair,rows = data.get('compare'),data.get('rows')
    if not isinstance(pair,list) or len(pair)!=2 or not all(map(label,pair)) or pair[0]==pair[1]:
        raise ValueError('Select two distinct video labels')
    if not isinstance(rows,list):
        raise ValueError('Provide the video rows')
    indexed = {}
    for i,row in enumerate(rows,1):
        if not isinstance(row,list) or len(row)!=7:
            raise ValueError(f'Row {i}: expected seven entries')
        key,kind,days,second,audience,starts,kept = row
        if not all(map(label,[key,kind,audience])) or key in indexed:
            raise ValueError(f'Row {i}: missing labels or duplicate video')
        if not all(type(v)==int and 0<=v<=10**15 for v in (days,second,starts,kept)):
            raise ValueError(f'Row {i}: enter nonnegative whole numbers for times and counts')
        if not days or not second or not starts or kept>starts:
            raise ValueError(f'Row {i}: check window, checkpoint and eligible starts')
        indexed[key]=row
    if not all(key in indexed for key in pair):
        raise ValueError('Both selected videos must be present')
    left,right=[indexed[k] for k in pair]
    fields=['format','days','checkpointSeconds','audience']
    mismatch=[k for k,a,b in zip(fields,left[1:5],right[1:5]) if a!=b]
    if mismatch:
        raise ValueError('Unmatched '+', '.join(mismatch))
    rates = [Fraction(row[6],row[5]) for row in (left,right)]
    videos=[dict(video=row[0],starts=row[5],retained=row[6],
                 percent=round(float(rate*100),4),oneStartStepPoints=100/row[5])
            for row,rate in zip((left,right),rates)]
    return dict(window=dict(zip(fields,left[1:5])),videos=videos,
                secondMinusFirstPoints=round(float((rates[1]-rates[0])*100),4),
                excluded=[key for key in indexed if key not in pair])


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('input',type=Path)
    cli.add_argument('-o','--output',type=Path)
    args=cli.parse_args()
    try:
        output=json.dumps(compare(json.loads(args.input.read_text(encoding='utf-8-sig'))),indent=2,ensure_ascii=False)
        if args.output:
            with args.output.open('x',encoding='utf-8') as f:
                print(output,file=f)
        else:
            print(output)
    except (ValueError,OSError) as exc:
        cli.error(str(exc))
