"""Keep the 3rd-edition pages consistent with the exercise folders and
latex/: the front matter of every exercise (title, permalink, canonical_id,
redirect_from kept), the cards of every chapter page and its README (with the
answers each exercise has), the question bank, and
the exercise references of crossref.json. Run it after adding, moving or
splitting an exercise, then tools/fourth_edition.py.

usage: python3 tools/chapter_pages.py"""
import os,re,glob,json
def strip_ignore(t):
    while True:
        i=t.find('\\ignore{')
        if i<0: return t
        j=i+8; dep=1
        while dep:
            dep+={'{':1,'}':-1}.get(t[j],0); j+=1
        t=t[:i]+t[j:]
def labels(p):
    f='../latex/'+('knowledge+logic-exercises' if p=='knowledge-logic-exercises' else p)+'.tex'
    t=strip_ignore(re.sub(r'(?<!\\)%.*','',open(f).read()))
    return [ ((re.match(r'\s*\[([^\]]*)\]',m.group(2)) or re.search(r'\\label\{([^}]*)\}',m.group(2)) or [None,None])[1]) for m in re.finditer(r'\\begin\{(i|u|)exercise\}(.*?)\\end\{\1exercise\}',t,re.S)]
XREF={}
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','markdown'))
for d in sorted(x for x in glob.glob('[0-9]*-*') if os.path.isdir(x) and re.match(r'\d+-',x)):
    C=int(d.split('-')[0]); idx=open(d+'/index.md').read()
    perm=re.search(r'permalink: *(/[^/]+/)',idx).group(1)
    n=len(os.listdir(d+'/exercises')); L=labels(perm.strip('/')); assert len(L)==n,(d,len(L),n)
    for k,l in enumerate(L,1):
        if l and l not in XREF: XREF[l]=(f'{C}.{k}',f'{{{{site.baseurl}}}}{perm}ex_{k}')
    assert sorted(int(x[3:]) for x in os.listdir(d+'/exercises'))==list(range(1,n+1)),d
    for k in range(1,n+1):
        f=f'{d}/exercises/ex_{k}/index.md'; t=open(f).read()
        fm,body=t.split('---\n',2)[1:]
        new=f'layout: exercise\ntitle: Exercise {C}.{k}\npermalink: {perm}ex_{k}/\nbreadcrumb: {d}\ncanonical_id: ch{C}ex{k}\n'
        new+=''.join(l+'\n' for l in fm.splitlines() if l.startswith('redirect_from'))
        extra=[l for l in fm.splitlines() if l.split(':')[0] not in ('layout','title','permalink','breadcrumb','canonical_id','redirect_from')]
        if [e for e in extra if e.strip()]: print('EXTRA FM',f,extra)
        t2='---\n'+new+'---\n'+body
        if t2!=t: open(f,'w').write(t2)
    # README: the table of the exercises of the chapter and their answers
    title=open(d+'/README.md').readline().strip() if os.path.exists(d+'/README.md') else f'# {C}. '+' '.join(d.split('-')[1:])
    rows=[title,'','| **Exercise #** | **Answers** | **Markdown** |','|:------------|:-----------|:-----------------|']
    for k in range(1,n+1):
        a=f'{d}/exercises/ex_{k}/answers'; fs=sorted(os.listdir(a)) if os.path.isdir(a) else []
        st=[]
        if 'authorsanswer.md' in fs: st.append(f"[authors' solution](exercises/ex_{k}/answers/authorsanswer.md)")
        if 'communityanswer.md' in fs: st.append(f'[community solution](exercises/ex_{k}/answers/communityanswer.md)')
        q=f'[`Question`](exercises/ex_{k}/question.md)'
        if os.path.exists(f'{d}/exercises/ex_{k}/question4e.md'): q+=f', [`4th edition`](exercises/ex_{k}/question4e.md)'
        rows.append(f"| {k} | {', '.join(st) or 'none yet'} | {q} |")
    readme='\n'.join(rows)+'\n'
    if not os.path.exists(d+'/README.md') or open(d+'/README.md').read()!=readme: open(d+'/README.md','w').write(readme)
    # cards
    blocks=re.split(r'(<div class="card">.*?exercises/ex_\d+/question\.md %\}</p>)',idx,flags=re.S)
    cards=[b for b in blocks if b.startswith('<div class="card">')]
    tmpl=cards[0]
    out=[];k=0
    if len(cards)>n:
        cut=idx.index(cards[n-1])+len(cards[n-1])
        end=idx.index(cards[-1])+len(cards[-1])
        # drop the extra cards with the separator text before each
        idx=idx[:cut]+idx[end:].replace('</div>\n','',0); print('dropped',d,len(cards)-n)
    elif len(cards)<n:
        last=cards[-1]; end=idx.index(last)+len(last)
        sep=blocks[2]
        idx=idx[:end]+''.join(sep+re.sub(r'exercises/ex_\d+/question',f'exercises/ex_{i}/question',last) for i in range(len(cards)+1,n+1))+idx[end:]; print('added',d,n-len(cards))
    if True:
        pos=iter(range(1,10**6))
        def fix(m):
            b=m.group(0); k=next(pos)
            b=re.sub(r'exercises/ex_\d+/question',f'exercises/ex_{k}/question',b)
            lab=f' ({L[k-1]})' if L[k-1] else ''
            b=re.sub(r"<a href='[^']*' class=\"p-2\">Exercise [^<]*<",f"<a href='ex_{k}/' class=\"p-2\">Exercise {k}{lab}<",b)
            b=re.sub(r"(class=\"p-2\">Exercise [^<]*</a>)(?:\{% include answered\.html[^%]*%\})?",lambda m:m.group(1)+f'{{% include answered.html ex="{d}/exercises/ex_{k}" %}}',b)
            b=re.sub(r"bookmark\('[^']*'\)",f"bookmark('ch{C}ex{k}')",b)
            b=re.sub(r'<i id="[^"]*"',f'<i id="ch{C}ex{k}"',b)
            return b
        idx2=re.sub(r'<div class="card">.*?exercises/ex_\d+/question\.md %\}</p>',fix,idx,flags=re.S)
        if idx2!=idx: print('fixed cards',d)
        idx=idx2
    ks=[int(x) for x in re.findall(r'exercises/ex_(\d+)/question',idx)]
    assert ks==list(range(1,n+1)),(d,ks)
    for k in range(1,n+1):
        for pat in (f"href='ex_{k}/'",f"bookmark('ch{C}ex{k}')",f'id="ch{C}ex{k}"'):
            assert idx.count(pat)==1,(d,k,pat)
    open(d+'/index.md','w').write(idx)

cf='../crossref.json'; raw=open(cf).read(); head,body=raw.split('---',2)[1:]
ch=0
def rep(m):
    global ch
    l=m.group(1)
    if l in XREF:
        v,lk=XREF[l]; new=f'{{"label": "{l}", "value": "{v}", "link": "{lk}"}}'
        if new!=m.group(0): ch+=1; print('xref',m.group(0),'->',v,lk.split('}}')[1])
        return new
    print('xref label not in tex',l); return m.group(0)
sec=re.search(r'"exerciseRef":\s*\[(.*?)\]',body,re.S)
newsec=re.sub(r'\{"label": "([^"]*)", "value": "[^"]*", "link": "[^"]*"\}',rep,sec.group(1))
body=body[:sec.start(1)]+newsec+body[sec.end(1):]
open(cf,'w').write('---'+head+'---'+body); print('xref changed',ch)

# question bank: every exercise of every chapter, in book order
QB=['---\nlayout: questionbank\ntitle: Question Bank\npermalink: /question_bank/\nbreadcrumb: questionbank\n---\n\n{% include mathjax_support %}\n']
for d in sorted((x for x in glob.glob('[0-9]*-*') if os.path.isdir(x) and re.match(r'\d+-',x)),key=lambda x:int(x.split('-')[0])):
    C=int(d.split('-')[0]); perm=re.search(r'permalink: *(/[^/]+/)',open(d+'/index.md').read()).group(1); L=labels(perm.strip('/'))
    for k,l in enumerate(L,1):
        lab=f' ({l})' if l else ''
        QB.append(f"""<br>
<div class="card">
    <div class="card-header p-2">
        <a href='{{{{ site.baseurl }}}}{perm}ex_{k}/' class="p-2">Exercise {C}.{k}{lab}</a>{{% include answered.html ex="{d}/exercises/ex_{k}" %}}
        <button type="button" class="btn btn-dark float-right" title="Bookmark Exercise" onclick="bookmark('ch{C}ex{k}');" href="#"><i id="ch{C}ex{k}" class="fas fa-bookmark" style="color:white"></i></button>
    </div>
    <div class="card-body">
        <p class="card-text">{{% include_relative {d}/exercises/ex_{k}/question.md %}}</p>
    </div>
</div>
""")
# then the exercises that only the 4th edition has (markdown/4e-<n>-<Title>)
for d in sorted(glob.glob('4e-*-*/'),key=lambda x:int(x.split('-')[1])):
    d=d.rstrip('/'); c=int(d.split('-')[1])
    for k in range(1,len(os.listdir(d+'/exercises'))+1):
        fm=open(f'{d}/exercises/ex_{k}/index.md').read().split('---\n',2)[1]
        title=re.search(r'^title: *(.*)$',fm,re.M).group(1); url=re.search(r'^permalink: *(.*)$',fm,re.M).group(1)
        QB.append(f"""<br>
<div class="card">
    <div class="card-header p-2">
        <a href='{{{{ site.baseurl }}}}{url}' class="p-2">{title} (new in the 4th edition)</a>{{% include answered.html ex="{d}/exercises/ex_{k}" %}}
        <button type="button" class="btn btn-dark float-right" title="Bookmark Exercise" onclick="bookmark('ch4e{c}ex{k}');" href="#"><i id="ch4e{c}ex{k}" class="fas fa-bookmark" style="color:white"></i></button>
    </div>
    <div class="card-body">
        <p class="card-text">{{% include_relative {d}/exercises/ex_{k}/question.md %}}</p>
    </div>
</div>
""")
open('questbank.md','w').write('\n'.join(QB)); print('questbank cards',len(QB)-1)
