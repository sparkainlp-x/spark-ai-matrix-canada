# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""USA pilot archetype logic. Classical toy, synthetic proxies only.
No real organisation, partnership, funding or prediction claim."""
import math, random
ARCH={
 # reach, consent_friction, cultural, disability_jobs, cost, replication, sponsor_risk, anchor
 "museum":      dict(reach=.70,friction=.35,cultural=.95,disability=.60,cost=.80,replication=.70,sponsor=.40,anchor=.90),
 "library":     dict(reach=.60,friction=.20,cultural=.85,disability=.70,cost=.40,replication=.90,sponsor=.20,anchor=.85),
 "university":  dict(reach=.80,friction=.30,cultural=.70,disability=.50,cost=.60,replication=.80,sponsor=.35,anchor=.75),
 "disability_org":dict(reach=.45,friction=.15,cultural=.80,disability=.95,cost=.35,replication=.65,sponsor=.25,anchor=.95),
 "small_city":  dict(reach=.55,friction=.25,cultural=.90,disability=.65,cost=.50,replication=.75,sponsor=.30,anchor=.90),
 "conference":  dict(reach=.90,friction=.45,cultural=.60,disability=.40,cost=.90,replication=.60,sponsor=.60,anchor=.55),
}
W=dict(reach=.18,friction=.15,cultural=.15,disability=.15,cost=.12,replication=.10,sponsor=.07,anchor=.08)
def score(a,w=W):
    return (w['reach']*a['reach']+w['friction']*(1-a['friction'])+w['cultural']*a['cultural']
      +w['disability']*a['disability']+w['cost']*(1-a['cost'])+w['replication']*a['replication']
      +w['sponsor']*(1-a['sponsor'])+w['anchor']*a['anchor'])
def equity(a): return a['disability']*a['cultural']*a['anchor']
def ranking(w=W): return sorted(ARCH,key=lambda k:-score(ARCH[k],w))
def equal_budget(name,budget=10.0):
    a=ARCH[name]; n=budget/a['cost']  # fractional pilots, proxy
    reach=1-(1-a['reach']*(1-a['friction']))**n
    return n,reach
def years(n0,r,target=.22,pop=8.2e9):
    # logistic years to target share
    T=target*pop; return math.log((T/(pop-T))/(n0/(pop-n0)))/r
def diffusion():
    seed=years(1,24*.01*.8*.9)
    booster=years(20000,24*.015*.8*.9)
    hubs=booster/1.39  # hub rate growth proxy from prior diffusion toy
    return seed,booster,hubs
def hub_placement(rng):
    cities=sorted([rng.lognormvariate(0,1.2) for _ in range(60)],reverse=True)
    def sim(order):
        adopted=[0.001]*60; hubs=set(order[:10])
        for yr in range(200):
            for i in range(60):
                r=.25*(2.2 if i in hubs else 1.0)
                adopted[i]+=r*adopted[i]*(1-adopted[i])
            tot=sum(c*a for c,a in zip(cities,adopted))/sum(cities)
            if tot>=.22: return yr+1,min(adopted)
        return 200,min(adopted)
    return sim(list(range(60))),sim(list(range(59,-1,-1)))
def consent_tailored(rng):
    fr=[rng.uniform(.1,.6) for _ in range(20)]
    def worst(alloc):
        return min((1-f)*(.5+.5*a) for f,a in zip(fr,alloc))
    uniform=[1/20]*20
    raw=[f for f in fr]; s=sum(raw); tailored=[x/s for x in raw]
    return worst(tailored),worst(uniform)
def gate(sponsor_score,identity,consent):
    # score never gates; identity AND consent only
    return 1.0 if (identity and consent) else 0.0
def alignment(anchored,steps=500):
    x=0.0
    for _ in range(steps):
        x+=0.01*(1-x)  # drift to homogenised mean
        if anchored: x*=0.98  # home anchor pull
    return 1-x
def calibration(rng):
    true=rng.uniform(-1,1); errs=[]
    for n in (1,2,3):
        obs=[true+rng.gauss(0,.3) for _ in range(n)]
        # 3-way adds observer reference, modelled as extra averaging
        est=sum(obs)/n; errs.append(abs(est-true))
    return errs  # 1,2,3 way abs errors, averaged in audit
def houses(specialist,rng):
    refs=[i*math.pi/3 for i in range(5)]
    if specialist:
        return sum(math.cos(r-r) for r in refs)/5
    mean=sum(refs)/5
    return sum(math.cos(mean-r) for r in refs)/5
def utility(hubs,cost=.02): return math.log1p(hubs)-cost*hubs
def fragment(rng):
    vec=[rng.gauss(0,1) for _ in range(64)]
    norm=math.sqrt(sum(v*v for v in vec)); vec=[v/norm for v in vec]
    dist=vec[::8]  # distributed 12.5%
    cont=vec[:8]
    fid=lambda f: sum(v*v for v in f)**.5
    return fid(dist)*2.8, fid(cont)  # scaled reconstruction proxy, capped in audit
