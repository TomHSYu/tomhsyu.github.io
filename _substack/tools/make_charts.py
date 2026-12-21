import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
for f in fm.findSystemFonts():
    if "Inter" in f: fm.fontManager.addfont(f)
plt.rcParams.update({"font.family":"Inter","font.size":11,"axes.edgecolor":"#bbbbbb",
  "axes.labelcolor":"#666666","xtick.color":"#666666","ytick.color":"#666666",
  "axes.spines.top":False,"axes.spines.right":False,"axes.grid":True,"grid.color":"#e8e8e8",
  "grid.linewidth":0.8,"axes.axisbelow":True})
BLUE,ORANGE,GRAY,INK,INK2="#257de0","#f47230","#9c9c9c","#191919","#666666"
I1="/mnt/project-files/substack/01-genai-competition/charts/"
I3="/mnt/project-files/substack/02-ai-autonomy-levels/charts/"
def head(fig,title,sub):
    fig.text(0.04,0.95,title,fontsize=15,fontweight="bold",color=INK,va="top")
    fig.text(0.04,0.885,sub,fontsize=10.5,color=INK2,va="top")
def foot(fig,src):
    fig.text(0.04,0.03,src,fontsize=8.5,color=INK2)
def save(fig,p): fig.savefig(p,dpi=200,facecolor="white"); plt.close(fig)

# --- Issue 1, chart 1: retention
fig=plt.figure(figsize=(7.28,4.6)); ax=fig.add_axes([0.09,0.18,0.62,0.62])
m=[0,1,3,6,12]
ax.plot(m,[100,77,65,55,45],color=BLUE,lw=2,marker="o",ms=6)
ax.plot(m,[100,65,50,40,30],color=ORANGE,lw=2,marker="o",ms=6)
ax.plot([0,3,12],[100,80,70],color=GRAY,lw=2,ls=(0,(4,3)),marker="o",ms=6)
for y,lab,c in [(45,"ChatGPT  ~45%",BLUE),(30,"Claude  ~30%",ORANGE),(70,"Netflix / Spotify  ~70%",GRAY)]:
    ax.text(12.4,y,lab,va="center",fontsize=10,color=INK)
    ax.plot([12.15],[y],marker="s",ms=0)
ax.set_xlim(0,12); ax.set_ylim(0,105); ax.set_xticks(m); ax.set_xticklabels(["Start","1","3","6","12 mo"])
ax.set_yticks([0,25,50,75,100]); ax.set_yticklabels([f"{v}%" for v in [0,25,50,75,100]])
ax.spines["left"].set_visible(False); ax.tick_params(length=0)
head(fig,"AI subscribers leave twice as fast as streamers","Share of new paying subscribers still paying, by months since first payment")
foot(fig,"Source: Egan, Russel, Shi & Yao (2026), Fiserv card data. Values approximate, as reported in the paper.\nStreaming benchmark reported at 3 and 12 months only; the dashed line joins those points.")
save(fig,I1+"1-retention.png")

# --- Issue 1, chart 2: multihoming slope
fig=plt.figure(figsize=(7.28,4.6)); ax=fig.add_axes([0.1,0.14,0.86,0.66])
ax.plot([0,1],[44,28],color=ORANGE,lw=2,marker="o",ms=8)
ax.text(-0.05,44,"44%",ha="right",va="center",fontsize=13,fontweight="bold",color=INK)
ax.text(1.05,28,"28%",ha="left",va="center",fontsize=13,fontweight="bold",color=INK)
ax.text(1.05,23,"Fewer Claude users keep\nChatGPT as well, as each\nAI now does both jobs",fontsize=9.5,color=INK2,va="top")
ax.set_xlim(-0.22,1.58); ax.set_ylim(0,55); ax.set_xticks([0,1]); ax.set_xticklabels(["June 2024","April 2026"],fontsize=11)
ax.set_yticks([0,10,20,30,40,50]); ax.set_yticklabels([f"{v}%" for v in [0,10,20,30,40,50]])
ax.spines["left"].set_visible(False); ax.tick_params(length=0); ax.grid(axis="x",visible=False)
head(fig,"Fewer people pay for two AIs","Share of Claude subscribers who also pay for ChatGPT")
foot(fig,"Source: Egan, Russel, Shi & Yao (2026), Fiserv card data.")
save(fig,I1+"2-multihoming.png")

# --- Issue 1, chart 3: release effect
fig=plt.figure(figsize=(7.28,4.4)); ax=fig.add_axes([0.09,0.16,0.86,0.62])
vals=[0.69,0.63,0.0]; labs=["Release month","Month after","Two months after"]
b=ax.bar(range(3),vals,width=0.55,color=BLUE)
for i,(v,t) in enumerate(zip(vals,["+0.69 pp (+25%)","+0.63 pp (+23%)","≈ 0"])):
    ax.text(i,v+0.03,t,ha="center",fontsize=11,fontweight="bold",color=INK)
ax.set_xticks(range(3)); ax.set_xticklabels(labs,fontsize=11); ax.set_ylim(0,0.85)
ax.set_yticks([0,0.25,0.5,0.75]); ax.set_yticklabels(["0","0.25 pp","0.50 pp","0.75 pp"])
ax.spines["left"].set_visible(False); ax.tick_params(length=0); ax.grid(axis="x",visible=False)
head(fig,"Switching jumps for two months after a better model ships","Extra consumer switching to a provider after it releases a better model, in percentage points")
foot(fig,"Source: Egan, Russel, Shi & Yao (2026). Percent change is relative to the baseline switching rate.")
save(fig,I1+"3-release-switching.png")

# --- Issue 3, chart 1: mechanism flow
fig=plt.figure(figsize=(7.28,3.9)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,100); ax.set_ylim(0,60); ax.axis("off")
fig.text(0.04,0.94,"How better AI can mean less autonomy",fontsize=15,fontweight="bold",color=INK,va="top")
fig.text(0.04,0.86,"When one team reviews both steps of a workflow",fontsize=10.5,color=INK2,va="top")
boxes=[("Proposals get\nbetter","AI plans improve",BLUE),("More proposals\ngo out unreviewed","firm delegates more",BLUE),
       ("Reviewers get\nbusier","shared reviewers",ORANGE),("Fewer orders go\nout unreviewed","46% → 43% in the\npaper's example",ORANGE)]
w,h,y=20.5,24,16; xs=[3,27.5,52,76.5]
for x,(t,s,c) in zip(xs,boxes):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0,rounding_size=1.5",fc="white",ec=c,lw=2))
    ax.text(x+w/2,y+h-6.5,t,ha="center",va="center",fontsize=10.5,fontweight="bold",color=INK)
    ax.text(x+w/2,y+5.5,s,ha="center",va="center",fontsize=8.8,color=INK2)
for x in xs[:-1]:
    ax.add_patch(FancyArrowPatch((x+w+0.3,y+h/2),(x+w+3.7,y+h/2),arrowstyle="-|>",mutation_scale=14,color=INK2,lw=1.5))
ax.text(3,6,"Illustrative parameters from Dai & Swaminathan (2026), arXiv 2612.25861. Theory, not measured data.",fontsize=8.5,color=INK2)
save(fig,I3+"1-mechanism.png")

# --- Issue 3, chart 2: siloed over-delegation
fig=plt.figure(figsize=(7.28,3.8)); ax=fig.add_axes([0.25,0.2,0.62,0.55])
ax.barh([1,0],[8.5,37.5],height=0.5,color=[BLUE,ORANGE])
ax.text(8.5+1,1,"8.5%",va="center",fontsize=12,fontweight="bold",color=INK)
ax.text(37.5+1,0,"37.5%",va="center",fontsize=12,fontweight="bold",color=INK)
ax.set_yticks([1,0]); ax.set_yticklabels(["Whole-workflow\noptimum","Planning manager\nacting alone"],fontsize=10.5,color=INK)
ax.set_xlim(0,45); ax.set_xticks([0,10,20,30,40]); ax.set_xticklabels([f"{v}%" for v in [0,10,20,30,40]])
ax.spines["bottom"].set_visible(False); ax.spines["left"].set_visible(False); ax.tick_params(length=0); ax.grid(axis="y",visible=False)
head(fig,"Siloed managers hand AI 4× too much","Share of planning decisions the AI executes without approval. The silo forgoes 26% of the value.")
foot(fig,"Source: numerical example in Dai & Swaminathan (2026). Illustrative parameters, not measured data.")
save(fig,I3+"2-silo-overdelegation.png")

# --- Issue 3, chart 3: OAL ladder
lv=[("OAL 0","Report","AI reports; people decide","Dashboards"),
    ("OAL 1","Advise","AI proposes; people approve every action","AI-drafted clinical notes"),
    ("OAL 2","Default","Actions go ahead unless overridden in time","Zalando pricing"),
    ("OAL 3","Bounded execute","AI acts within hard limits","Self-merging coding agents"),
    ("OAL 4","Execute & negotiate","AI deals with outside parties under rules","Walmart supplier talks"),
    ("OAL 5","Managed domain","AI runs a domain within firm-set goals","Electricity-market rebidding")]
ramp=["#cce3fd","#9dc8f7","#6aabf1","#338ced","#2370cd","#0f4a96"]
fig=plt.figure(figsize=(7.28,5.2)); ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,100); ax.set_ylim(0,100); ax.axis("off")
fig.text(0.04,0.955,"Six levels of AI autonomy in operations",fontsize=15,fontweight="bold",color=INK,va="top")
fig.text(0.04,0.905,"Each level grades a workflow, not a model",fontsize=10.5,color=INK2,va="top")
for i,(c,n,d,e) in enumerate(lv):
    y=10+i*12.3; x0=4+i*3
    ax.add_patch(FancyBboxPatch((x0,y),15,10,boxstyle="round,pad=0,rounding_size=1",fc=ramp[i],ec="none"))
    ax.text(x0+7.5,y+5,c,ha="center",va="center",fontsize=10.5,fontweight="bold",color="white" if i>=3 else INK)
    ax.text(x0+18,y+6.8,n,fontsize=10.5,fontweight="bold",color=INK,va="center")
    ax.text(x0+18,y+2.8,d,fontsize=9.2,color=INK2,va="center")
    ax.text(97,y+5,e,fontsize=9.2,color=INK,va="center",ha="right",style="italic")
ax.text(97,85,"Example",fontsize=8.5,color=INK2,ha="right")
ax.text(4,3,"Source: Table 1, Dai & Swaminathan (2026). Example placements are the authors' judgment.",fontsize=8.5,color=INK2)
save(fig,I3+"3-autonomy-levels.png")
