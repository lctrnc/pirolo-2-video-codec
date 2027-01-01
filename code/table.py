# Rebuilds Table 2 from results/short_clips.csv (Bjontegaard difference on PSNR-Y, PCHIP). Run from the release folder.
import csv,math,collections
import numpy as np
from scipy.interpolate import PchipInterpolator as P
D=collections.defaultdict(list)
for r in csv.DictReader(open('results/short_clips.csv')):D[r['clip'],r['codec']].append((float(r['psnr_y_db']),math.log(float(r['bytes_per_frame']))))
def bd(a,b):
    a,b=sorted(a),sorted(b);lo,hi=max(a[0][0],b[0][0]),min(a[-1][0],b[-1][0]);x=np.linspace(lo,hi,100);return 100*math.exp(np.mean(P(*zip(*a))(x)-P(*zip(*b))(x)))
for c in dict.fromkeys(k[0] for k in D):print(f"{c:14s}",*(f"{n} {bd(D[c,n],D[c,'H.264']):5.1f}" for n in('H.265','Pirolo 2.0','AV1')))
