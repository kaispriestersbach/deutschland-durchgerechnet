from pathlib import Path
import csv, sys, os, time, json
os.environ['HF_HUB_OFFLINE']='1'
os.environ['TOKENIZERS_PARALLELISM']='false'
import mlx.core as mx
from mlx_lm import load
from mlx_lm.generate import batch_generate
from mlx_lm.models.cache import make_prompt_cache

AUFTRAG=Path('anweisung.txt').read_text()
def daten():
    for path in sorted(Path('.').glob('*/bogen.csv')):
        with path.open() as f:
            data=csv.reader(f,delimiter=';')
            next(data)

            for party,page,key,body,*rest in data:
                assert not any(rest)
                yield key,body


if __name__=='__main__':
    data=list(daten())
    model,tok=load('qwen')
    template=tok.apply_chat_template([dict(role='system',content=AUFTRAG),dict(role='user',content='Eingabe: @@TEXT@@')],tokenize=False,add_generation_prompt=True)
    prefix,tail=template.split('@@TEXT@@')
    cache=make_prompt_cache(model)
    model(mx.array([tok.encode(prefix)]),cache=cache)
    mx.eval([c.state for c in cache])
    print("Gemeinsamer Präfix",len(tok.encode(prefix)),flush=True)
    if len(sys.argv)>1:
        data=[d for d in data if d[0].startswith('fdp')][400:430]+data[1350:1360]+data[3200:3210]+data[6900:6910]+data[-12:]
        target=Path('probe4.jsonl')
    else:
        target=Path('abgabe.jsonl')
    done=set(json.loads(line)[0] for line in target.read_text().splitlines()) if target.exists() else set()
    jobs=[(key,tok.encode(body+tail)) for key,body in data if key not in done]
    jobs.sort(key=lambda t:len(t[1]))
    start=time.monotonic()
    with target.open('a') as f:
        for i in range(0,len(jobs),96):
            keys,prompts=zip(*jobs[i:i+96])
            result=batch_generate(model,tok,list(prompts),prompt_caches=[cache]*len(keys),max_tokens=64,completion_batch_size=48,prefill_batch_size=12,return_token_ids=True)
            for k,t,ids in zip(keys,result.texts,result.token_ids):
                f.write(json.dumps([k,t,len(ids)],ensure_ascii=False)+'\n')
            f.flush()
            print(i+len(keys),len(jobs),round(time.monotonic()-start,1),result.stats,flush=True)
