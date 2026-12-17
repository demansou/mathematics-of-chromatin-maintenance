"""Exact arithmetic. Illustrative inputs only."""
from fractions import Fraction as F
from pathlib import Path


def fiber_metrics(d, g, p, s):
    """Fixed number of reference units. No fiber mean exists at zero count."""
    count = 1-d+d*p
    total = (1-d)*g+d*p*s
    return count, total, total/count if count else None


def growth_rows():
    yield 'case,d,g,p,s,count,total_area,mean_area'
    for case, g, p, s in [
        ('few', F(5,4), F(1,2), F(3,4)),
        ('small', F(5,4), F(3,4), F(1,2)),
        ('empty', F(1), F(0), F(1)),
        ('reference', F(1), F(1), F(1)),
    ]:
        for d in (F(0), F(1,4), F(2,7), F(1,2), F(3,4), F(1)):
            row = (case, d, g, p, s, *fiber_metrics(d, g, p, s))
            yield ','.join('' if v is None else str(v) for v in row)


def scenarios():
    weights = ['scar_volume,relative_density,effective_share,max_residual']
    for f in (F(1,100), F(1,20), F(1,10)):
        for k in (0,1,4,10,36,76,396):
            w = k*f/(1-f+k*f)
            weights.append(f'{f},{k},{w},{F(1,5)/(1-w)}')
    steps = ['sequence,interval,burden,deficit']
    for tag, series in [('early',[1,0]), ('late',[0,1]), ('even',[F(1,2)]*2)]:
        x = 0
        for i,b in enumerate(series+[0]*4,1):
            x = F(3,4)*x+b
            steps.append(f'{tag},{i},{b},{x}')
    return {name:'\n'.join(rows)+'\n' for name,rows in
            [('sensitivity.csv',weights),('trajectories.csv',steps),('growth.csv',growth_rows())]}


if __name__ == '__main__':
    for name,data in scenarios().items():
        Path('evidence',name).write_text(data)
