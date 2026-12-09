import csv,sys,numpy as np
# usage: evalprev.py horizon_date obs_new_cases obs_cum_cases obs_new_deaths obs_cum_deaths
hd=sys.argv[1]; oc,occ,od,ocd=map(int,sys.argv[2:6])
Q=[.05,.1,.15,.2,.25,.3,.35,.4,.45,.5,.55,.6,.65,.7,.75,.8,.85,.9,.95]
import glob
for f in sorted(glob.glob('forecasts/all/numbers/*_full.csv')):
    for r in csv.DictReader(open(f)):
        if r['horizon_date']!=hd: continue
        v=[float(x) for x in list(r.values())[8:]]
        obs={('cases','new'):oc,('cases','cumulative'):occ,('deaths','new'):od,('deaths','cumulative'):ocd}[(r['metric'],r['type'])]
        pos=np.interp(obs,v,Q,left=0.0,right=1.0) if v[0]<v[-1] else 0.5
        print(f.split('/')[-1][:10],r['horizon'],r['metric'],r['type'],'med',v[9],'90%',v[0],v[18],'obs',obs,'pos %.2f'%pos)
for f in sorted(glob.glob('forecasts/all/turning_points/*_full.csv'))[-1:]:
    for r in csv.DictReader(open(f)):
        if r['horizon']=='+1': print(r['metric'],r['event'],r['probability'])
