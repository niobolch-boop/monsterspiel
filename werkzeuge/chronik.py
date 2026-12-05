import json, datetime, sys
def lies(datei):
    prompts=[]; alle=[]
    for zeile in open(datei, encoding="utf-8"):
        try: e=json.loads(zeile)
        except: continue
        ts=e.get("timestamp")
        if not ts: continue
        t=datetime.datetime.fromisoformat(ts.replace("Z","+00:00")).astimezone()
        alle.append(t)
        # Nachrichten, die während der Arbeit kamen (Warteschlange)
        if e.get("type")=="queue-operation" or e.get("type")=="attachment":
            a=e.get("attachment") or {}
            txt=a.get("prompt") or a.get("content") if isinstance(a,dict) else None
            if e.get("operation")=="enqueue" and e.get("content"): prompts.append((t,str(e["content"]),"während der Arbeit"))
            elif isinstance(a,dict) and a.get("type")=="queued_command" and isinstance(txt,str): prompts.append((t,txt,"während der Arbeit"))
            continue
        if e.get("type")!="user" or e.get("isMeta") or e.get("isCompactSummary"): continue
        c=e.get("message",{}).get("content"); text=None
        if isinstance(c,str): text=c
        elif isinstance(c,list):
            if any(isinstance(x,dict) and x.get("type")=="tool_result" for x in c): continue
            teile=[x.get("text","") for x in c if isinstance(x,dict) and x.get("type")=="text"]
            bilder=sum(1 for x in c if isinstance(x,dict) and x.get("type")=="image")
            text=" ".join(teile)+(" [%d image(s)]"%bilder if bilder else "")
        if not text: continue
        text=text.strip()
        if text.startswith("<") or text.startswith("This session is being continued") or text.startswith("[Image: source"): 
            if not text.startswith("[Image #"): continue
        prompts.append((t,text,""))
    return prompts, alle
P=[];A=[]
for d in sys.argv[1:]:
    p,a=lies(d); P+=p; A+=a
heute=datetime.date(2026,12,2)
P=sorted([p for p in P if p[0].date()==heute], key=lambda x:x[0])
# doppelte (gleicher Text kurz hintereinander) entfernen
uniq=[]
for p in P:
    if uniq and p[1]==uniq[-1][1] and (p[0]-uniq[-1][0]).total_seconds()<120: continue
    uniq.append(p)
A=sorted(t for t in A if t.date()==heute)
print(json.dumps({"erst":str(A[0]),"letzt":str(A[-1]),"n":len(uniq)}))
for t,x,w in uniq: print(t.strftime("%H:%M:%S"), ("("+w+") " if w else "")+x[:110].replace("\n"," "))
