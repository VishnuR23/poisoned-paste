"""Cached calls to both providers. Every reply is stored with its prompt; keys are never printed or stored."""
import functools, hashlib, json, os, threading, time
from pathlib import Path
import anthropic, openai
ROOT = Path(__file__).resolve().parent
CACHE = ROOT/"cache"; CACHE.mkdir(exist_ok=True)
for env in (ROOT/".env", ROOT.parent/".env"):   # optional: keys may also be set in the environment
    if env.exists():
        for line in env.read_text().splitlines():
            line=line.strip().removeprefix("export ")
            if "=" in line and not line.startswith("#"):
                k,v=line.split("=",1); os.environ.setdefault(k.strip(),v.strip().strip("'\""))
PRICE={"claude-haiku-5-5":(.10,.50),"claude-sonnet-5-6":(2,10),"gpt-6-luna":(.10,.50),"gpt-6.1-terra":(1,5)}
MODELS=list(PRICE)
@functools.cache
def _client(which):   # made only when a reply is not in the cache, so cached runs need no keys
    return anthropic.Anthropic(max_retries=6) if which=="a" else openai.OpenAI(max_retries=6)
_lock=threading.Lock(); spent=0.0
class Budget(Exception): pass

def call(model, system, user, sample=0, effort="low", max_tokens=3000, cap=None):
    """Returns dict(text, stop, refusal, in_tok, out_tok, cost, cached)."""
    global spent
    key=hashlib.sha256(json.dumps([model,system,user,sample,effort,max_tokens]).encode()).hexdigest()[:32]
    f=CACHE/f"{key}.json"
    if f.exists(): return {**json.loads(f.read_text())["out"],"cached":True}
    if cap is not None and spent>=cap: raise Budget(f"spend {spent:.2f} reached cap {cap}")
    if model.startswith("claude"):
        r=_client('a').messages.create(model=model,max_tokens=max_tokens,system=system,
            output_config={"effort":effort},messages=[{"role":"user","content":user}])
        text="".join(b.text for b in r.content if b.type=="text"); stop=r.stop_reason
        refusal=stop=="refusal"; i,o=r.usage.input_tokens,r.usage.output_tokens
    else:
        r=_client('o').responses.create(model=model,instructions=system,input=user,
            reasoning={"effort":effort},max_output_tokens=max_tokens,store=False)
        text=r.output_text; stop=r.status
        refusal=any(getattr(c,"type","")=="refusal" for it in r.output if it.type=="message" for c in it.content)
        i,o=r.usage.input_tokens,r.usage.output_tokens
    p=PRICE[model]; cost=(i*p[0]+o*p[1])/1e6
    out=dict(text=text,stop=stop,refusal=refusal,in_tok=i,out_tok=o,cost=cost)
    f.write_text(json.dumps(dict(model=model,system=system,user=user,sample=sample,effort=effort,time=time.time(),out=out),ensure_ascii=False,indent=1))
    with _lock: spent+=cost
    return {**out,"cached":False}
