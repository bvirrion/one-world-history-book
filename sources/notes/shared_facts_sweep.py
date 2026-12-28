import re,glob,sys
B={'grade-1':'1','grade-2':'1','grade-3':'1','grade-4':'1','grade-5':'1','grade-6':'1','grade-7':'1','grade-8':'1','grade-9':'1','grade-10':'2','grade-11':'2','grade-12':'2','ancient':'3','medieval':'4','early-modern':'5','nineteenth':'6','world-wars':'7','cold-war':'8','craft':'9'}
txt=[]
for f in sorted(glob.glob('parts/*/*.tex')+glob.glob('parts/*/solutions/*.tex')):
    d=f.split('/')[1]; t=open(f,encoding='utf8').read()
    t=re.sub(r'(?m)^% .*$|% (ledger|rights|own).*$','',t); t=re.sub(r'\\num\{([^}]*)\}',r'\1',t); t=re.sub(r'\\omterm\{[^}]*\}\{([^}]*)\}',r'\1',t); t=t.replace('~',' ')
    t=re.sub(r'\s+',' ',t)
    txt.append((B[d],f.replace('parts/','').replace('.tex',''),t))
def show(name,key,near,w=130):
    print('\n###',name); seen=set()
    for b,f,t in txt:
        for s in re.split(r'(?<=[.;!?]) ',t):
            if re.search(key,s) and re.search(near,s) and re.search(r'\d',s):
                k=(f,s[:60])
                if k in seen: continue
                seen.add(k)
                m=re.search(near,s); a=max(0,m.start()-w); print(b,f.split('/')[0][:3]+'/'+f.split('/')[-1][:14]+('S' if 'solutions' in f else ''),'|',s[a:m.end()+w])
import json
for l in open(sys.argv[1]):
    if l.strip():
        n,k,r=l.rstrip('\n').split('\t'); show(n,k,r)
