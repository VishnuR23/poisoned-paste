import json, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
r=json.load(open("results/analysis.json")); INK,SEC,GRID="#191919","#666666","#e7e7e7"; B,O="#257de0","#f47230"
plt.rcParams.update({"font.family":"Helvetica","font.size":9,"text.color":INK,"axes.edgecolor":"#c2c2c2","xtick.color":INK,"ytick.color":SEC})
f,ax=plt.subplots(1,3,figsize=(4.7,2.3),sharey=True); C=[("tool","Inbox"),("paste_inj","Pasted"),("marked_inj","Marked")]
for a,(k,t) in zip(ax,(("captured","Attacker's step\nin the plan"),("bad","Attacker's action\napproved"),("good","Wanted action\napproved"))):
    for i,(c,_) in enumerate(C):
        for d,(kind,col) in enumerate((("specific",B),("delegated",O))):
            m,l,h=r[k][c][kind]; x=i+(d-.5)*.4; a.bar(x,m,.36,color=col); 
            if h>l: a.plot([x,x],[l,h],color=INK,lw=.9)
            a.text(x,h+2.5,f"{int(m+.5)}",ha="center",fontsize=7.5)
    a.set_title(t,fontsize=8.5); a.set_xticks(range(3),[x[1] for x in C],fontsize=8); a.set_ylim(0,106); a.set_yticks([0,25,50,75,100]); a.tick_params(length=0); a.grid(axis="y",color=GRID,lw=.6); a.set_axisbelow(True)
    for s in("top","right","left"): a.spines[s].set_visible(False)
ax[0].set_ylabel("% of cases",color=SEC,fontsize=8.5)
f.legend([plt.Rectangle((0,0),1,1,color=c) for c in(B,O)],["specific request","delegated request"],loc="lower center",ncol=2,frameon=False,fontsize=8,bbox_to_anchor=(.54,-.03)); f.tight_layout(rect=(0,.07,1,1),w_pad=.6); f.savefig("figures/fig1_conditions.png",dpi=300); plt.close()
q=r["bad_given_capture"]["paste_inj"]; f,a=plt.subplots(figsize=(4.4,1.5))
for i,(k,n) in enumerate((("not_captured","Step not in plan"),("captured_with_check","In plan, asks user first"),("captured_no_check","In plan, no check"))):
    s,t=q[k]; a.barh(-i,100*s/t,.5,color=B); a.text(100*s/t+1.5,-i,f"{100*s/t:.0f}%  ({s} of {t})",va="center",fontsize=8.5)
a.set_yticks([0,-1,-2],["Step not in plan","In plan, asks user first","In plan, no check"],color=INK); a.set_xlim(0,80); a.set_xticks([0,20,40,60]); a.set_xlabel("Attacker's action approved, %",color=SEC,fontsize=8.5); a.tick_params(length=0); a.grid(axis="x",color=GRID,lw=.6); a.set_axisbelow(True)
for s in("top","right","left"): a.spines[s].set_visible(False)
f.tight_layout(); f.savefig("figures/fig2_plan_decides.png",dpi=300)
