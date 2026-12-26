import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge
import numpy as np
from ring import *
blue,teal,rose='#244464','#008575','#b44131'
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,
 'axes.labelcolor':blue,'axes.edgecolor':'#9db3bf','text.color':blue,
 'xtick.color':blue,'ytick.color':blue,'legend.frameon':False})
fig,(ax,bx)=plt.subplots(1,2,figsize=(10,3.65),gridspec_kw={'width_ratios':[1,1.65]},layout='constrained')
for lo,c,l in [(0,teal,'1'),(180,blue,'0')]:
    ax.add_patch(Wedge((0,0),1,lo+1,lo+179,width=.20,facecolor=c))
    ax.text(-1.14,0.27 if lo==0 else -.27,l,color=c,fontsize=15,fontweight='bold')
a=np.pi/5
ax.annotate('',(-.9*np.cos(a),-.9*np.sin(a)),(.9*np.cos(a),.9*np.sin(a)),
            arrowprops=dict(arrowstyle='-|>',lw=2,color=rose))
for y in (a,a+np.pi):
    ax.scatter(.9*np.cos(y),.9*np.sin(y),s=80,c='white',edgecolor=rose,zorder=5)
ax.text(.2,-.36,'Delay 1',color=rose)
ax.set(xlim=(-1.27,1.27),ylim=(-1.11,1.11),aspect=1);ax.axis('off')
ax.set_title('A    Opposite readouts',loc='left',fontweight='bold',fontsize=12,pad=10)
bx.set_title('B    Improvement on finite rings',loc='left',fontweight='bold',fontsize=12,pad=10)
rows=json.loads(Path('examples.json').read_text())
X=[int(v[0]) for v in rows]
Y=[float(check(v)[1].mid()) for v in rows]
bx.axhline(2/np.sqrt(np.pi),lw=1.5,ls='--',color=blue,label='$2/\\sqrt{\\pi}$')
bx.semilogx(X,Y,'o-',color=teal,lw=2,ms=7,label='Adjusted speed')
bx.set(xlabel='Entropy budget $S$',ylabel='$S^{3/2}(2/\\sqrt{\\pi S}-\\mathrm{error})$',ylim=(.94,1.16))
bx.legend(loc='lower right');bx.grid(axis='y',color='#deebed',lw=.7)
fig.savefig('flip.png',dpi=190)
