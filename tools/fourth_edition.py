"""Build the 4th-edition layer of aima-exercises on top of the 3rd-edition
pages, which stay where they are: one page per 4e chapter (markdown/4e-<n>.md,
URL /4e/<n>/), the page of the names the 4e book cites (/4e/names/), and
_data/names4e.json, read by the exercise layout and the search box.

usage: python3 tools/fourth_edition.py"""
import json,os,re,sys,glob
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
NAMES=os.path.join(R,'tools','names4e.json')
MD=R+'/markdown'
CH4=[(1,'Introduction','I'),(2,'Intelligent Agents','I'),(3,'Solving Problems by Searching','II'),
 (4,'Search in Complex Environments','II'),(5,'Adversarial Search and Games','II'),(6,'Constraint Satisfaction Problems','II'),
 (7,'Logical Agents','III'),(8,'First-Order Logic','III'),(9,'Inference in First-Order Logic','III'),
 (10,'Knowledge Representation','III'),(11,'Automated Planning','III'),(12,'Quantifying Uncertainty','IV'),
 (13,'Probabilistic Reasoning','IV'),(14,'Probabilistic Reasoning over Time','IV'),(15,'Probabilistic Programming','IV'),
 (16,'Making Simple Decisions','IV'),(17,'Making Complex Decisions','IV'),(18,'Multiagent Decision Making','IV'),
 (19,'Learning from Examples','V'),(20,'Learning Probabilistic Models','V'),(21,'Deep Learning','V'),
 (22,'Reinforcement Learning','V'),(23,'Natural Language Processing','VI'),(24,'Deep Learning for Natural Language Processing','VI'),
 (25,'Computer Vision','VI'),(26,'Robotics','VI'),(27,'Philosophy, Ethics, and Safety of AI','VII'),(28,'The Future of AI','VII')]
PARTS={'I':'Artificial Intelligence','II':'Problem-solving','III':'Knowledge, reasoning, and planning',
 'IV':'Uncertain knowledge and reasoning','V':'Machine Learning','VI':'Communicating, perceiving, and acting','VII':'Conclusions'}
# 3e chapter -> 4e chapter; None: no 4e counterpart
MAP={1:1,2:2,3:3,4:4,5:5,6:6,7:7,8:8,9:9,10:11,11:11,12:10,13:12,14:13,15:14,16:16,17:17,18:19,19:None,
     20:20,21:22,22:23,23:23,24:25,25:26,26:27}
# sections of the 3e drafts that the 4e moved to another chapter
SEC={'17.5':18,'17.6':18,'18.10':21,'23.4':24}

def strip_ignore(t):
    while True:
        i=t.find('\\ignore{')
        if i<0: return t
        j=i+8; dep=1
        while dep: dep+={'{':1,'}':-1}.get(t[j],0); j+=1
        t=t[:i]+t[j:]
chapters=[]
for d in sorted([x for x in glob.glob(MD+'/[0-9]*-*') if os.path.isdir(x) and re.match(r'\d+-',os.path.basename(x))],key=lambda x:int(os.path.basename(x).split('-')[0])):
    C=int(os.path.basename(d).split('-')[0])
    idx=open(d+'/index.md').read()
    perm=re.search(r'permalink: */([^/]+)/',idx).group(1)
    title3=re.search(r'^title: *(.*)$',idx,re.M).group(1).strip()
    tf=R+'/latex/'+('knowledge+logic-exercises' if perm=='knowledge-logic-exercises' else perm)+'.tex'
    raw=strip_ignore(re.sub(r'(?m)(?<!\\)%(?! *id=).*$','',open(tf).read()))
    exs=[]
    for k,m in enumerate(re.finditer(r'\\begin\{(i|u|)exercise\}(.*?)\\end\{\1exercise\}(?=([^\n]*\n[^\n]*))',raw,re.S),1):
        sec=re.search(r'section=([\d.]+)',m.group(3))
        exs.append(dict(c3=C,n=k,dir=os.path.basename(d),perm=perm,sec=sec.group(1) if sec else None))
    assert len(exs)==len(os.listdir(d+'/exercises')),d
    chapters.append((C,title3,exs))
names=json.load(open(NAMES))
byex={}
for e in names:
    if e.get('c3'):
        byex.setdefault((e['c3'],e['n']),[]).append(e['name'])
        if e.get('variant'): byex.setdefault((e['c3'],e['variant']),[]).append(e['name'])
groups={c:[] for c,_,_ in CH4}; orphans=[]
for C,t3,exs in chapters:
    for e in exs:
        nm=byex.get((C,e['n']),[])
        c4=int(nm[0].split('.')[0]) if nm else SEC.get(e['sec'],MAP[C])
        e['names']=nm; e['c4']=c4
        (groups[c4] if c4 else orphans).append(e)
# the exercises that only the 4th edition has, from latex/4e/<stem>-exercises.tex
# (one file per chapter, the stems of the authors' sources), one folder
# markdown/4e-<n>-<Title> per chapter written by tools/tex2site.py; they have no
# 3rd-edition number, only the name of the authors' source (% name=<n>.NAME)
def chapdir(c): return f'4e-{c}-'+'-'.join(re.sub(r'[^A-Za-z0-9 ]','',dict((c,t) for c,t,_ in CH4)[c]).split())
NEW={}
for tex in sorted(glob.glob(f'{R}/latex/4e/*-exercises.tex')):
    nm4=re.findall(r'^% name=(\d+)\.(\S+) section=',open(tex).read(),re.M)
    c=int(nm4[0][0]); assert all(int(x)==c for x,_ in nm4),tex
    NEW[c]=(chapdir(c),[n for _,n in nm4])
newex={}
for c,(d,nm4) in sorted(NEW.items()):
    assert len(nm4)==len(os.listdir(f'{MD}/{d}/exercises')),d
    for k,n in enumerate(nm4,1):
        e=dict(c4=c,k=k,dir=d,name=f'{c}.{n}',url=f'/4e/{c}/{n}/'); groups[c].append(e); newex[e['name']]=e
    # README of the folder: the exercises new in the chapter and their answers, as for the 3rd edition
    rows=[f'# {c}. '+dict((c_,t) for c_,t,_ in CH4)[c]+' (exercises new in the 4th edition)','',
          '| **Exercise** | **Answers** | **Markdown** |','|:------------|:-----------|:-----------------|']
    for k,n in enumerate(nm4,1):
        a=f'{MD}/{d}/exercises/ex_{k}/answers'; fs=sorted(os.listdir(a)) if os.path.isdir(a) else []
        st=[f"[authors' solution](exercises/ex_{k}/answers/authorsanswer.md)"]*('authorsanswer.md' in fs)
        st+=[f'[community solution](exercises/ex_{k}/answers/communityanswer.md)']*('communityanswer.md' in fs)
        rows.append(f"| {c}.{n} | {', '.join(st) or 'none yet'} | [`Question`](exercises/ex_{k}/question.md) |")
    open(f'{MD}/{d}/README.md','w').write('\n'.join(rows)+'\n')

CARD="""<br>
<div class="card">
    <div class="card-header p-2">
        <a href='{{{{ site.baseurl }}}}/{perm}/ex_{n}/' class="p-2">{head}</a>{{% include answered.html ex="{dir}/exercises/ex_{n}" %}}
        <button type="button" class="btn btn-dark float-right" title="Bookmark Exercise" onclick="bookmark('ch{c3}ex{n}');" href="#"><i id="ch{c3}ex{n}" class="fas fa-bookmark" style="color:white"></i></button>
    </div>
    <div class="card-body">
        <p class="card-text">{{% include_relative {dir}/exercises/ex_{n}/{qfile} %}}</p>
    </div>
</div>
"""
CARD4="""<br>
<div class="card">
    <div class="card-header p-2">
        <a href='{{{{ site.baseurl }}}}{url}' class="p-2">Exercise {name} (new in the 4th edition)</a>{{% include answered.html ex="{dir}/exercises/ex_{k}" %}}
        <button type="button" class="btn btn-dark float-right" title="Bookmark Exercise" onclick="bookmark('ch4e{c4}ex{k}');" href="#"><i id="ch4e{c4}ex{k}" class="fas fa-bookmark" style="color:white"></i></button>
    </div>
    <div class="card-body">
        <p class="card-text">{{% include_relative {dir}/exercises/ex_{k}/question.md %}}</p>
    </div>
</div>
"""
def head(e):
    old=f'{e["c3"]}.{e["n"]} in the 3rd edition'
    return f'Exercise {" = ".join(e["names"])} ({old})' if e['names'] else f'Exercise {old}'
def qfile(e):
    """a 3rd-edition exercise whose text changed in the 4th edition shows the new text"""
    return 'question4e.md' if os.path.exists(f'{MD}/{e["dir"]}/exercises/ex_{e["n"]}/question4e.md') else 'question.md'
def has_authors(e):
    k=e['k'] if 'k' in e else e['n']
    return os.path.exists(f'{MD}/{e["dir"]}/exercises/ex_{k}/answers/authorsanswer.md')
BADGES=('A badge next to the title tells whether the exercise has the solution of the authors of the book, '
        'a community solution or student answers. ')
def page(fname,perm,title,intro,exs):
    body=''.join(CARD4.format(**e) if 'k' in e else CARD.format(head=head(e),qfile=qfile(e),**e) for e in exs)
    if not exs: body='\n<p>No exercises for this chapter yet.</p>\n'
    open(f'{MD}/{fname}','w').write(f"""---
layout: chapter
title: {title}
permalink: {perm}
breadcrumb: 4th edition
---

{{% include mathjax_support %}}

# {title}

{intro}
{body}""")
for c,t,p in CH4:
    prev=f'<a href="{{{{ site.baseurl }}}}/4e/{c-1}/">&larr; Chapter {c-1}</a>' if c>1 else ''
    nxt=f'<a href="{{{{ site.baseurl }}}}/4e/{c+1}/">Chapter {c+1} &rarr;</a>' if c<28 else ''
    intro=(f'The exercises of chapter {c} of the 4th edition: each card links to the page of the exercise, which '
           'keeps its 3rd-edition number, and shows the name under which the book cites it, if any, and the text of the 4th edition'
           +('; the exercises new in the 4th edition have only their name. ' if any('k' in e for e in groups[c]) else '. ')+
           BADGES+f'<a href="{{{{ site.baseurl }}}}/4e/">All chapters</a>. {prev} {nxt}')
    page(f'4e-{c}.md',f'/4e/{c}/',f'{c}. {t}',intro,groups[c])
page('4e-other.md','/4e/other/','Exercises without a 4th-edition chapter',
     'The 3rd edition had a chapter, Knowledge in Learning, that the 4th edition no longer has; its exercises stay here. '
     '<a href="{{ site.baseurl }}/4e/">All chapters</a>.',orphans)
# table of contents of the 4e
toc=['<ul>']; part=None
for c,t,p in CH4:
    if p!=part:
        if part: toc.append('    </ul>\n  </li>')
        toc.append(f'  <li>\n    <span>Part {p} {PARTS[p]}</span>\n    <ul>'); part=p
    na=sum(map(has_authors,groups[c]))
    toc.append(f'      <li><a href="{{{{ site.baseurl }}}}/4e/{c}/">{c}. {t}</a> ({len(groups[c])}'+(f', {na} with the authors\' solution' if na else '')+')</li>')
toc.append('    </ul>\n  </li>\n  <li><a href="{{ site.baseurl }}/4e/other/">Exercises without a 4th-edition chapter</a> ('+str(len(orphans))+')</li>\n</ul>')
open(R+'/_includes/toc4e.html','w').write('\n'.join(toc)+'\n')
rows=[]
cited={e['name'] for e in names}
for e in sorted(names+[dict(name=n) for n in newex if n not in cited],key=lambda e:(int(e['name'].split('.')[0]),e['name'])):
    if e.get('c3'):
        ch=[x for x in chapters if x[0]==e['c3']][0][2][e['n']-1]
        rows.append(f"| {e['name']} | [{e['c3']}.{e['n']}]({{{{ site.baseurl }}}}/{ch['perm']}/ex_{e['n']}/) |")
    elif e['name'] in newex:
        rows.append(f"| {e['name']} | [new in the 4th edition]({{{{ site.baseurl }}}}{newex[e['name']]['url']}) |")
    else:
        rows.append(f"| {e['name']} | not on this site yet |")
open(f'{MD}/4e-names.md','w').write("""---
layout: page
title: Exercises named in the 4th edition
permalink: /4e/names/
---

The 4th edition refers to its online exercises by names such as Exercise 6.NARY, where the number is the
chapter. This table gives the page of each name that the book cites, or that the authors' exercise files give;
the search box accepts these names too.

| Name | Exercise (3rd-edition number) |
|------|-------------------------------|
"""+'\n'.join(rows)+'\n')
os.makedirs(R+'/_data',exist_ok=True)
json.dump({e['name']:{'url':f"/{[x for x in chapters if x[0]==e['c3']][0][2][e['n']-1]['perm']}/ex_{e['n']}/",'c3':e['c3'],'n':e['n']}
           for e in names if e.get('c3')}|{n:{'url':e['url'],'c4':e['c4'],'k':e['k']} for n,e in newex.items()},
          open(R+'/_data/names4e.json','w'),indent=1,sort_keys=True)
# canonical_id -> names, for the exercise layout
json.dump({f"ch{e['c3']}ex{e['n']}":{'chapter':e['c4'],'title':dict((c,t) for c,t,_ in CH4).get(e['c4']),'names':e['names']} for _,_,exs in chapters for e in exs}
          |{f"ch4e{e['c4']}ex{e['k']}":{'chapter':e['c4'],'title':dict((c,t) for c,t,_ in CH4)[e['c4']],'names':[e['name']],'url':e['url']} for e in newex.values()},
          open(R+'/_data/exercise4e.json','w'),indent=1)
open(f'{MD}/4e.md','w').write('''---
layout: page
title: 4th edition
permalink: /4e/
---

This page arranges the exercises by the chapters of the 4th edition, with the number of exercises of each
chapter in parentheses; the pages keep their 3rd-edition numbers, and the
[names cited in the 4th edition]({{ site.baseurl }}/4e/names/) lead to the same pages.

{% include toc4e.html %}
''')
print({c:len(g) for c,g in groups.items()},'other',len(orphans),'named',len(byex))
