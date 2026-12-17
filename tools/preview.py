import re,sys,json,subprocess
def render(path,state=None,out=None):
    s=open(path).read()
    m=re.search(r'data-dc-script[^>]*>(.*?)</script>',s,re.S)
    js=m.group(1)
    st=json.dumps(state or {})
    prog='class DCLogic{constructor(p){this.state={}}setState(x){Object.assign(this.state,x)}}\n'+js+f'''
const c=new Component({{}}); Object.assign(c.state,{st});
const v=c.renderVals();
const clean=o=>Array.isArray(o)?o.map(clean):(o&&typeof o==='object')?Object.fromEntries(Object.entries(o).filter(([k,x])=>typeof x!=='function').map(([k,x])=>[k,clean(x)])):o;
console.log(JSON.stringify(clean(v)));'''
    open('/tmp/p.js','w').write(prog)
    V=json.loads(subprocess.check_output(['node','/tmp/p.js']))
    body=s[s.index('</helmet>')+9:s.index('</x-dc>')]
    helmet=re.search(r'<helmet>(.*?)</helmet>',s,re.S).group(1)
    def get(ctx,expr):
        cur=ctx
        for p in expr.strip().split('.'):
            cur=cur.get(p) if isinstance(cur,dict) else None
        return cur
    def expand(txt,ctx):
        # sc-for
        while True:
            mm=re.search(r'<sc-for list="\{\{\s*([\w.]+)\s*\}\}" as="(\w+)"[^>]*>(.*?)</sc-for>',txt,re.S)
            if not mm: break
            lst=get(ctx,mm.group(1)) or []
            rep=''.join(expand(mm.group(3),{**ctx,mm.group(2):it}) for it in lst)
            txt=txt[:mm.start()]+rep+txt[mm.end():]
        while True:
            mm=re.search(r'<sc-if value="\{\{\s*([\w.]+)\s*\}\}"[^>]*>(.*?)</sc-if>',txt,re.S)
            if not mm: break
            txt=txt[:mm.start()]+(mm.group(2) if get(ctx,mm.group(1)) else '')+txt[mm.end():]
        return re.sub(r'\{\{\s*([\w.]+)\s*\}\}',lambda k:str(get(ctx,k.group(1)) if get(ctx,k.group(1)) is not None else ''),txt)
    html='<html><head><meta charset=utf-8>'+helmet+'</head><body style="margin:0">'+expand(body,V)+'</body></html>'
    open(out,'w').write(html)
if __name__=='__main__':
    render(sys.argv[1],json.loads(sys.argv[2]) if len(sys.argv)>2 else None,sys.argv[3] if len(sys.argv)>3 else '/tmp/pv.html')
