import re, json
from collections import Counter
STOP=set("the a an and or of to in is are was were it this that with for on as by".split())
def sentences(text): return [s.strip() for s in re.split(r"(?<=[.!?])\s+",text.strip()) if s.strip()]
def words(s): return [w for w in re.findall(r"[a-z0-9]+",s.lower()) if w not in STOP]
def similarity(a,b):
    A,B=set(words(a)),set(words(b))
    return len(A&B)/max(1,(len(A)*len(B))**0.5)
def textrank(text,iters=30,damping=0.85):
    sents=sentences(text); n=len(sents)
    if n==0: raise ValueError("empty text")
    sim=[[0 if i==j else similarity(sents[i],sents[j]) for j in range(n)] for i in range(n)]
    scores=[1.0/n]*n
    for _ in range(iters):
        new=[]
        for i in range(n):
            rank=(1-damping)/n
            for j in range(n):
                denom=sum(sim[j]) or 1
                rank+=damping*sim[j][i]/denom*scores[j]
            new.append(rank)
        scores=new
    return sents,scores
def summarise(text,n=2):
    sents,scores=textrank(text)
    top=sorted(range(len(sents)),key=lambda i:-scores[i])[:n]
    chosen=[sents[i] for i in sorted(top)]
    return {"summary":" ".join(chosen),"sentences_in":len(sents),"sentences_out":len(chosen),
            "compression":round(len(chosen)/len(sents),3),
            "audit":["extractive only: no sentences invented"]}
TEXT=("Deep sleep cuts ESP32 current to microamps. The board wakes on a timer to read sensors. "
"Sensors report temperature and humidity over I2C. Battery life improves when deep sleep dominates the duty cycle. "
"A large battery also extends runtime but adds weight. Deep sleep plus a modest battery is the practical sweet spot.")
def run_demo(): return json.dumps(summarise(TEXT,2),indent=2)
