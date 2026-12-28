# termctx.py <book> <folder>: links per term outside the defining chapter, with samples
import re,glob,collections,random,sys
random.seed(5)
b,fo=sys.argv[1:3]
c=collections.defaultdict(list); own=collections.Counter()
for f in sorted(glob.glob('parts/%s/**/*.tex'%fo,recursive=True)):
    s=open(f).read(); sl=f.split('/')[-1][3:-4]
    for m in re.finditer(r'\\omterm\{([^{}]*)\}\{([^{}]*)\}',s):
        lab=m[1].split(':'); t=m[2].lower()
        if lab[2]==sl: own[(t,m[1])]+=1; continue
        l=re.sub(r'\\omterm\{[^{}]*\}\{([^{}]*)\}?',r'\1',s[max(0,m.start()-160):m.start()])[-42:]; r=re.sub(r'\\omterm\{[^{}]*\}\{([^{}]*)\}?',r'\1',s[m.end():m.end()+70])[:26]
        c[(t,m[1])].append((f.split('/')[-1][:2]+('s' if 'solutions' in f else ''),(l+'['+m[2]+']'+r).replace('\n',' ')))
for (t,l),v in sorted(c.items(),key=lambda x:-len(x[1])):
    print('%d %s > %s: %s'%(len(v),t,':'.join(l.split(':')[2:]),' | '.join(n+' '+x for n,x in random.sample(v,min(3 if len(v)>3 else 1,len(v))))))
