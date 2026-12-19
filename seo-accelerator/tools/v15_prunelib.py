import re,json,subprocess
def _rules(c,cb):
    out=[];i=0;n=len(c)
    while i<n:
        j=c.find('{',i)
        if j<0: out.append(c[i:]);break
        head=c[i:j];d=1;k=j+1
        while k<n and d:
            if c[k]=='{':d+=1
            elif c[k]=='}':d-=1
            k+=1
        body=c[j+1:k-1]
        if head.strip().startswith('@'):
            if re.match(r'\s*@(media|supports|layer|container)',head):
                inner=_rules(body,cb)
                if inner.strip(): out.append(head+'{'+inner+'}')
            else: out.append(head+'{'+body+'}')
        else:
            ps=[];dep=0;cur=''
            for ch in head:
                if ch in '([':dep+=1
                elif ch in ')]':dep-=1
                if ch==',' and dep==0: ps.append(cur.strip());cur=''
                else: cur+=ch
            ps.append(cur.strip());r=cb(ps,body)
            if r: out.append(r)
        i=k
    return ''.join(out)
def prune(css,url):
    sels=set()
    _rules(css,lambda ps,body:(sels.update(ps),None)[1])
    json.dump(sorted(sels),open('sels.json','w'))
    print(subprocess.run(['node','prune.js',url,'sels.json','selres.json'],capture_output=True,text=True).stdout.strip())
    ok=json.load(open('selres.json'))
    def cb(ps,body):
        keep=[p for p in ps if ok.get(p,True)]
        return ','.join(keep)+'{'+body+'}' if keep and body.strip() else ''
    return _rules(css,cb)
