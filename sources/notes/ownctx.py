import re,glob,sys,random
random.seed(1)
fo=sys.argv[1]; W=set(sys.argv[2:])
for f in sorted(glob.glob('parts/%s/**/*.tex'%fo,recursive=True)):
    s=open(f).read()
    for m in re.finditer(r'\\omterm\{([^{}]*)\}\{([^{}]*)\}',s):
        if m[2].lower() in W: print(f.split('/')[-1][:2],(s[max(0,m.start()-45):m.start()]+'['+m[2]+']'+s[m.end():m.end()+30]).replace('\n',' '))
