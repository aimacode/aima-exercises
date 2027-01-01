"""Turn the questions of latex/4e/<stem>-exercises.tex into the pages of the
exercises new in the 4th edition: markdown/4e-<n>-<Chapter>/exercises/ex_<k>/
(index.md and question.md, k = order in the file), the figures in figures/
(the PDFs of latex/figures/ as SVG, PNG and JPG as they are, every TikZ
picture compiled with pdflatex), and the references of the questions as
crossref anchors, whose missing labels are added to crossref.json when --aux
gives the .aux files of the book. The published exercises whose
4th-edition text differs are in latex/4e/changed/, each with the page of the
site it belongs to (page=<chapter>.<n> of the 3rd edition): their text goes
to question4e.md in that page's folder. Run it after editing a latex/4e file, then
tools/inline_figures.py, tools/chapter_pages.py and tools/fourth_edition.py.

The chapter 21 pages were laid out by hand (#1127) and are skipped unless
named. The same converter, in Markdown mode (answer_markdown), turns the body
of an answer into Markdown with $ math, for the answers/ files.

usage: python3 tools/tex2site.py [stem ...] [--aux DIR] [--keep-figures]"""
import os,re,sys,json,glob,shutil,subprocess,tempfile,html,hashlib
R=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
sys.path.insert(0,os.path.join(R,'tools'))
SITE='https://aimacode.github.io/aima-exercises/figures/'
HAND={'deep-learning'}
CH4={1:'Introduction',2:'Intelligent Agents',3:'Solving Problems by Searching',4:'Search in Complex Environments',
 5:'Adversarial Search and Games',6:'Constraint Satisfaction Problems',7:'Logical Agents',8:'First-Order Logic',
 9:'Inference in First-Order Logic',10:'Knowledge Representation',11:'Automated Planning',12:'Quantifying Uncertainty',
 13:'Probabilistic Reasoning',14:'Probabilistic Reasoning over Time',15:'Probabilistic Programming',
 16:'Making Simple Decisions',17:'Making Complex Decisions',18:'Multiagent Decision Making',19:'Learning from Examples',
 20:'Learning Probabilistic Models',21:'Deep Learning',22:'Reinforcement Learning',23:'Natural Language Processing',
 24:'Deep Learning for Natural Language Processing',25:'Computer Vision',26:'Robotics',
 27:'Philosophy, Ethics, and Safety of AI',28:'The Future of AI'}
def chapdir(c): return f'4e-{c}-'+'-'.join(re.sub(r'[^A-Za-z0-9 ]','',CH4[c]).split())

# ---------------------------------------------------------------- LaTeX basics
def strip_comments(t):
    out=[]; verb=False
    for line in t.split('\n'):
        # a % inside verbatim is text, not a comment
        if re.search(r'\\begin\{(verbatim|lstlisting)\}',re.split(r'(?<!\\)%',line)[0]): verb=True
        if verb:
            out.append(line)
            if re.search(r'\\end\{(verbatim|lstlisting)\}',line): verb=False
            continue
        m=re.search(r'(?<!\\)%',line)
        if not m: out.append(line); continue
        if line[:m.start()].strip()=='': continue
        out.append(line[:m.start()]+'\x03')      # a % at the end of a line eats the newline
    t='\n'.join(out)
    # a comment after a control word ends the word, as in TeX
    t=re.sub(r'(\\[A-Za-z]+)\x03\n[ \t]*',r'\1{}',t)
    return re.sub(r'\x03\n[ \t]*','',t).replace('\x03','')
def group(t,i):
    """t[i]=='{': (content, index after the closing brace)"""
    d=0; j=i
    while j<len(t):
        c=t[j]
        if c=='\\': j+=2; continue
        if c=='{': d+=1
        elif c=='}':
            d-=1
            if d==0: return t[i+1:j],j+1
        j+=1
    raise ValueError('unbalanced: '+t[i:i+60])
def opt(t,i):
    """optional [..] at t[i] (after spaces): (content or None, index)"""
    j=i
    while j<len(t) and t[j] in ' \t': j+=1
    if j<len(t) and t[j]=='[':
        d=0
        for k in range(j,len(t)):
            if t[k]=='{': d+=1
            elif t[k]=='}': d-=1
            elif t[k]==']' and d==0: return t[j+1:k],k+1
    return None,i
def args(t,i,n,nopt=0):
    o=[]
    for _ in range(nopt):
        a,i=opt(t,i); o.append(a)
    for _ in range(n):
        while i<len(t) and t[i] in ' \t\n': i+=1
        if i<len(t) and t[i]=='{': a,i=group(t,i)
        elif i<len(t) and t[i]=='\\':
            m=re.match(r'\\([A-Za-z]+|.)',t[i:]); a=m.group(0); i+=m.end()
        else: a=t[i] if i<len(t) else ''; i+=1
        o.append(a)
    return o,i
def env_end(t,name,i):
    """index of the \\end{name} matching the \\begin{name} whose body starts at i, and after it"""
    pat=re.compile(r'\\(begin|end)\{'+re.escape(name)+r'\}'); d=1
    for m in pat.finditer(t,i):
        d+=1 if m.group(1)=='begin' else -1
        if d==0: return m.start(),m.end()
    raise ValueError('no \\end{%s}'%name)
def split_top(t,sep):
    """split at sep ('&' or '\\\\') outside braces and environments"""
    out=[]; d=0; e=0; j=0; last=0
    while j<len(t):
        c=t[j]
        if t.startswith('\\begin{',j): e+=1
        elif t.startswith('\\end{',j): e-=1
        if c=='\\' and sep=='\\\\' and t.startswith('\\\\',j) and d==0 and e==0:
            out.append(t[last:j]); j+=2
            o,k=opt(t,j)
            if o is not None and re.match(r'^[-\d.]+\w*$',o.strip()): j=k
            last=j; continue
        if c=='\\': j+=2; continue
        if c=='{': d+=1
        elif c=='}': d-=1
        elif c==sep and d==0 and e==0: out.append(t[last:j]); last=j+1
        j+=1
    out.append(t[last:]); return out

# ---------------------------------------------------------------- math
# the macros of the book (aima4e.sty, manual4e-oldexams.sty) in the forms MathJax 2 knows
MATH0={'given':r'\,|\,','eq':'=','pv':r'\mathbf{P}','P':r'\mathbf{P}','indep':r'\perp\!\!\!\perp','ci':r'\perp\!\!\!\perp',
 '<':r'\langle ','>':r'\rangle ','ra':r'\rangle ','bell':r'\boldsymbol{\ell}','argmax':r'\mathop{\rm argmax}',
 'argmin':r'\mathop{\rm argmin}','sgn':r'\mathop{\rm sign}','tab':r'\qquad','zt':'','1':r'\mathbf{1}','DollarSign':r'\$',
 'bnfeq':r'\rightarrow','bnfor':r'\mid ','ac':r',\,', 'bl':r'\;','JFK':r'\mathit{JFK}','SFO':r'\mathit{SFO}','elt':r'\,\in\,','stimes':r'\,\times\,',
 'covariance':r'\boldsymbol{\Sigma}','mean':r'\boldsymbol{\mu}','transpose':r'^\top','parents':r'\mathit{parents}',
 'sbv':r'\mathbf{v}','sx':r'\mathbf{x}','sbu':r'\mathbf{u}', 'Ecount':'K','Datum':'D','hmap':r'h_{\rm MAP}','hml':r'h_{\rm ML}','entails':r'\models','lequiv':r'\;\;\Leftrightarrow\;\;','Pac':r'\lt','etal':r'\textit{et al.}','prgex':''}
for v in 'XYEUZWVxyzue': MATH0[v]=r'\mathbf{%s}'%v
for v in ('Vcount',): MATH0[v]='d'
MATH1={'J':r'\mathit{#1}','mbf':r'\mathbf{#1}','smbf':r'\mathbf{#1}','noprog':r'\text{#1}','prog':r'\text{#1}','textsc':r'\text{#1}',
 'Act':r'\text{Action: }#1','Pre':r'\text{Precond: }#1','Eff':r'\text{Effect: }#1','lefteqn':'#1','term':r'\textbf{#1}',
 'key':r'\textbf{#1}','emph':r'\textit{#1}','ensuremath':'#1','termi':r'\textbf{#1}','var':r'\mathit{#1}',
 'ceiling':r'\lceil #1 \rceil', 'bnf':r'\mathit{#1}','bnft':r'\mathbf{#1}','qt':'\\text{\u201c}#1\\text{\u201d}','All':r'\forall\,#1\;\;'}
MATH2={'citex':'#1'}
def expand_macros(t,m0,m1,m2,user):
    for _ in range(20):
        out=[]; i=0; changed=False
        while i<len(t):
            mm=re.match(r'\\([A-Za-z]+|.)',t[i:]) if t[i]=='\\' else None
            if not mm: out.append(t[i]); i+=1; continue
            name=mm.group(1); j=i+mm.end()
            if name in user:
                n,body=user[name]; a,j=args(t,j,n)
                for k,x in enumerate(a): body=body.replace('#%d'%(k+1),x)
                out.append(body+(' ' if re.match(r'[A-Za-z]',t[j:j+1] or '') and re.search(r'\\[A-Za-z]+$',body) else '')); i=j; changed=True; continue
            if name in m0:
                v=m0[name]
                if v and re.search(r'\\[A-Za-z]+$',v) and re.match(r'[A-Za-z]',t[j:j+1] or ''): v+=' '
                out.append(v); i=j; changed=True; continue
            if name in m1:
                a,j=args(t,j,1); out.append(m1[name].replace('#1',a[0])); i=j; changed=True; continue
            if name in m2:
                a,j=args(t,j,2); out.append(m2[name].replace('#1',a[0]).replace('#2',a[1])); i=j; changed=True; continue
            out.append(mm.group(0)); i=j
        t=''.join(out)
        if not changed: break
    return t
def math(t,user):
    t=expand_macros(t,MATH0,MATH1,MATH2,user)
    t=re.sub(r'\\mbox\{\\bfseries\s*([^}]*)\}',r'\\mathbf{\1}',t)
    t=re.sub(r'\\makebox(\[[^\]]*\])*',r'\\mbox',t); t=t.replace('\\enskip','\\;')
    t=re.sub(r'\\begin\{array\}\{@\{\}([^}]*)\}',r'\\begin{array}{\1}',t)
    t=re.sub(r'(?<!\\)<',r'\\lt ',t); t=re.sub(r'(?<!\\)>',r'\\gt ',t)
    t=t.replace('\n',' ')
    return re.sub(r'  +',' ',t).strip()

# ---------------------------------------------------------------- figures
PRE=r"""\documentclass[11pt]{article}
\usepackage[paperwidth=21cm,paperheight=60cm,margin=1cm]{geometry}
\usepackage{amsmath,amssymb,amsfonts,mathrsfs,graphicx,xcolor,colortbl,multirow,multicol,array,booktabs,hhline,makecell,tikz,pgfplots,float,dsfont,units,cancel}
\pgfplotsset{compat=1.16}
\usetikzlibrary{arrows,arrows.meta,automata,bayesnet,calc,decorations.markings,matrix,positioning,shapes,shapes.geometric,fit,backgrounds}
\pagestyle{empty}\setlength{\parindent}{0pt}\textwidth=16cm\linewidth=16cm
\def\given{{\,|\,}}\def\eq{{\,{=}\,}}\def\pv{\mbox{\bfseries P}}\def\J#1{{\it #1}}\def\indep{\perp\!\!\!\perp}
\renewcommand{\P}{\mathbf{P}}\newcommand{\mbf}[1]{\mbox{{\rm\bfseries #1}}}\def\<{\langle}\def\>{\rangle}
\def\X{\mbf{X}}\def\x{\mbf{x}}\def\e{\mbf{e}}\def\E{\mbf{E}}\def\Y{\mbf{Y}}\def\y{\mbf{y}}
\newcommand{\term}[1]{{\bfseries #1}}\newcommand{\noprog}[1]{\mbox{{\sc #1}}}\def\DollarSign{\$}
\newcommand{\scaption}[1]{}\def\twolabel{\par\makebox[.4\textwidth]{(a)}\makebox[.4\textwidth]{(b)}}\newcommand{\exref}[1]{Exercise {\sc #1}}\def\columnbreak{}
\tikzstyle{max} = [draw,shape border rotate=120, isosceles triangle,  isosceles triangle apex angle=60, minimum size = 8ex]
\tikzstyle{min} = [draw,shape border rotate = -90, isosceles triangle,  isosceles triangle apex angle=60, minimum size = 8ex]
\tikzstyle{human} = [draw, diamond, minimum size = 10ex]
\tikzstyle{chance} = [circle, black, thin, draw, minimum size=10ex]
\tikzstyle{val} = [draw, minimum size = 8ex]
\tikzstyle{maxsmall} = [thick, draw, regular polygon, regular polygon sides=3, minimum height=1.1cm, scale=0.3]
\tikzstyle{minsmall} = [maxsmall, shape border rotate=180]
\tikzstyle{chancesmall} = [thick, draw, circle, minimum height=0.9cm, minimum width=0.9cm, scale=0.3]
\newcommand\bayesNet[1]{\begin{tikzpicture}[every node/.style={circle,draw,minimum size = 8ex},every path/.style={->, thick}]
#1
\end{tikzpicture}\\}
"""
class Figures:
    def __init__(self,keep):
        self.keep=keep; self.made=[]; self.problems=[]
    def out(self,name,ext): return os.path.join(R,'figures',name+ext)
    def finish_pdf(self,pdf,name):
        """pdf -> figures/name.svg, or .png when the svg is over 1 MB; returns the file name"""
        svg=self.out(name,'.svg'); png=self.out(name,'.png')
        subprocess.run(['pdftocairo','-svg',pdf,svg],check=True,capture_output=True)
        if os.path.getsize(svg)>1<<20:
            os.remove(svg); subprocess.run(['pdftocairo','-png','-r','150','-singlefile',pdf,png[:-4]],check=True,capture_output=True)
            self.made.append(name+'.png'); return name+'.png'
        if os.path.exists(png): os.remove(png)
        self.made.append(name+'.svg'); return name+'.svg'
    def source(self,path):
        """a figure of latex/figures (path as written in the latex) -> the file name in figures/"""
        base=os.path.join(R,'latex',path)
        cands=[base] if os.path.splitext(path)[1] else [base+e for e in ('.pdf','.png','.jpg','.eps')]
        cands=[c for c in cands if os.path.exists(c)]
        if not cands: self.problems.append('missing figure '+path); return None
        src=cands[0]; name,ext=os.path.splitext(os.path.basename(src))
        if ext in ('.png','.jpg','.jpeg'):
            shutil.copy(src,self.out(name,ext)); self.made.append(name+ext); return name+ext
        for e in ('.svg','.png'):
            if self.keep and os.path.exists(self.out(name,e)): self.made.append(name+e); return name+e
        with tempfile.TemporaryDirectory() as d:
            pdf=src
            if ext=='.eps':
                pdf=os.path.join(d,name+'.pdf'); subprocess.run(['epstopdf',src,'--outfile='+pdf],check=True,capture_output=True)
            return self.finish_pdf(pdf,name)
    def tikz(self,code,name,preamble):
        """compile a piece of LaTeX (a picture, or the body of a figure) -> file name in figures/"""
        for e in ('.svg','.png'):
            if self.keep and os.path.exists(self.out(name,e)): self.made.append(name+e); return name+e
        with tempfile.TemporaryDirectory() as d:
            gp='\\graphicspath{{%s/latex/}}\n'%R
            open(os.path.join(d,'f.tex'),'w').write(PRE+gp+preamble+'\n\\begin{document}\n'+code+'\n\\end{document}\n')
            r=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','f.tex'],cwd=d,capture_output=True,text=True)
            if r.returncode or not os.path.exists(os.path.join(d,'f.pdf')):
                err=[l for l in r.stdout.splitlines() if l.startswith('!')]
                self.problems.append(f'figure {name} does not compile: {err[:2]}'); return None
            subprocess.run(['pdfcrop','--margins','2',os.path.join(d,'f.pdf'),os.path.join(d,'c.pdf')],check=True,capture_output=True)
            return self.finish_pdf(os.path.join(d,'c.pdf'),name)

# ---------------------------------------------------------------- the converter
DECL={'bf':'b','bfseries':'b','em':'i','it':'i','itshape':'i','sl':'i','sc':'sc','scshape':'sc','tt':'code','ttfamily':'code',
      'rm':None,'small':None,'footnotesize':None,'large':None,'Large':None,'normalsize':None,'scriptsize':None,'centering':None}
WRAP={'textbf':'b','term':'b','key':'b','emph':'i','textit':'i','textsl':'i','J':'i','texttt':'code','underline':'u','textsc':'sc','noprog':'sc','prog':'sc','termi':'b','var':'i','bnf':'i','bnft':'b'}
DROP1={'rule','label','index','tindex','ntindex','vspace','vspace*','hspace','hspace*','vskip','setlength','epsfxsize','phantom','vphantom','caption*'}
DROP0={'tabhead','tabtop','tabbot','noindent','medskip','smallskip','bigskip','newpage','pagebreak','clearpage','hfill','vfill','centering','par','prgex',
       'TBstrut','Tstrut','Bstrut','columnbreak','raggedright','raggedleft','protect','relax','null','ignorespaces','suspend','resume',
       'tableofcontents','twolabel','linebreak','nolinebreak','break','strut','normalsize','small','footnotesize','enskip','quad','qquad'}
TEXT0={'ldots':'...','dots':'...','cdots':'...','%':'%','&':'&amp;','#':'#','_':'_','$':r'\$','{':'{','}':'}',' ':' ',',':'&thinsp;',
       ';':' ','!':'','/':'','-':'','@':'','DollarSign':r'\$','etal':'<i>et al.</i>','LaTeX':'LaTeX','TeX':'TeX',
       'i':'i','ss':'ß','textbackslash':'\\','textasciitilde':'~','S':'§','copyright':'©','pounds':'£','textbar':'|',
       'textless':'&lt;','textgreater':'&gt;','slash':'/','lbrack':'[','rbrack':']','checkmark':'&#10003;','bullet':'&bull;','star':'*','ac':','}
ACC={"'":'\u0301','`':'\u0300','^':'\u0302','"':'\u0308','~':'\u0303','c':'\u0327','v':'\u030c','=':'\u0304','u':'\u0306'}
class Page:
    """the state of one exercise page"""
    def __init__(self,c,name,user,preamble,figs,refs,owner,floats):
        self.c=c; self.name=name; self.user=user; self.preamble=preamble; self.figs=figs
        self.refs=refs; self.owner=owner; self.floats=floats; self.npic=0; self.counters=[]
        self.md=False        # Markdown mode (answers)
    def picname(self,label=None):
        self.npic+=1
        return re.sub(r'[^A-Za-z0-9.-]','-',label) if label else f'{self.c}-{self.name}-{self.npic}'.replace('.','-')
class Conv:
    def __init__(s,p): s.p=p
    # ---- chunks: ('t',inline) ('P',) ('B',block-lines)
    def run(s,t):
        s.out=[]; s._text(t); return s.out
    def emit(s,x):
        if s.out and s.out[-1][0]=='t': s.out[-1]=('t',s.out[-1][1]+x)
        else: s.out.append(('t',x))
    def par(s): s.out.append(('P',))
    def block(s,lines): s.out.append(('B',lines))
    def inline(s,t):
        """t converted, as one line of inline HTML (paragraphs as <br>)"""
        sub=Conv(s.p); ch=sub.run(t); return s.p_render_inline(ch)
    def p_render_inline(s,ch):
        parts=[]
        for c in ch:
            if c[0]=='t': parts.append(c[1])
            elif c[0]=='P': parts.append('<br>')
            else: parts.append(' '.join(l.strip() for l in c[1]))
        x=re.sub(r'\s+',' ',' '.join(parts)).strip()
        x=re.sub(r'(<br>\s*)+$','',x); x=re.sub(r'^(\s*<br>)+','',x)
        return re.sub(r'(<br>\s*){2,}','<br>',x).strip()
    def _text(s,t):
        i=0; n=len(t)
        while i<n:
            c=t[i]
            if c=='\\':
                i=s._cmd(t,i); continue
            if c=='$':
                if t.startswith('$$',i):
                    j=t.index('$$',i+2); s.display(t[i+2:j]); i=j+2; continue
                j=i+1
                while True:
                    j=t.index('$',j)
                    if t[j-1]!='\\': break
                    j+=1
                s.emit('$'+math(t[i+1:j],s.p.user)+'$'); i=j+1; continue
            if c=='{':
                g,j=group(t,i); s._group(g); i=j; continue
            if c=='}': i+=1; continue
            if c=='~': s.emit(' '); i+=1; continue
            if c=='\n':
                m=re.match(r'\n[ \t]*\n\s*',t[i:])
                if m: s.par(); i+=m.end(); continue
                s.emit(' '); i+=1; continue
            if t.startswith('``',i) or t.startswith("''",i): s.emit('"'); i+=2; continue
            if t.startswith('---',i): s.emit('&mdash;'); i+=3; continue
            if t.startswith('--',i): s.emit('&ndash;'); i+=2; continue
            if c=='`': s.emit("'"); i+=1; continue
            if c=='&': s.emit('&amp;'); i+=1; continue
            if c=='<': s.emit('&lt;'); i+=1; continue
            if c=='>': s.emit('&gt;'); i+=1; continue
            if c=='*' and s.p.md: s.emit('\\*'); i+=1; continue
            s.emit(c); i+=1
    def _group(s,g):
        m=re.match(r'\s*\\([A-Za-z]+)\b\s*',g)
        if m and m.group(1) in DECL:
            tag=DECL[m.group(1)]; body=g[m.end():]
            s.wrap(tag,body); return
        s._text(g)
    def wrap(s,tag,body):
        if tag is None: s._text(body); return
        x=s.inline(body)
        if not x: return
        if s.p.md:
            s.emit({'b':f'**{x}**','i':f'*{x}*','code':f'`{x}`','u':x,'sc':x}[tag]); return
        if tag=='sc': s.emit(f'<span style="font-variant:small-caps">{x}</span>')
        else: s.emit(f'<{tag}>{x}</{tag}>')
    def display(s,m):
        s.block(['$$'+math(m,s.p.user)+'$$'])
    def ref(s,kind,label,word=''):
        s.p.refs.add((kind,label))
        if s.p.md: s.emit(f'{word}{label}'); return
        s.emit(f'{word}<a class="{kind}" title="" href="#">{label}</a>')
    def figref(s,label):
        fl=s.p.floats
        if label in fl: s.emit(f'Figure {fl[label]}'); return
        if label in s.p.owner:
            s.emit('the figure of Exercise '); s.ref('exerciseRef',s.p.owner[label]); return
        # a figure that a 3rd-edition page shows without a number: as that page says, "the figure below"
        if label in PAGEIMGS and not EXFIGS.get(label):
            s.emit('the figure below')
            s.p.pending_floats.append(['<figure>',f'  <img src="{PAGEIMGS[label]}" alt="{label}" style="max-width:100%">','</figure>']); return
        # a figure of a 3rd-edition exercise page (crossref kind insideExerciseFigRef)
        s.ref('insideExerciseFigRef' if label in EXFIGS else 'insideBookFigRef',label,'Figure ')
    def _cmd(s,t,i):
        m=re.match(r'\\([A-Za-z]+\*?|.)',t[i:]); name=m.group(1); j=i+m.end()
        if name=='\\':
            o,k=opt(t,j)
            if o is not None: j=k
            if j<len(t) and t[j]=='*': j+=1
            s.par(); return j
        if name in ('(','['):
            close='\\)' if name=='(' else '\\]'; k=t.index(close,j)
            if name=='(': s.emit('$'+math(t[j:k],s.p.user)+'$')
            else: s.display(t[j:k])
            return k+2
        if name=='begin':
            a,j=args(t,j,1); return s.env(a[0],t,j)
        if name in ACC and not name.isalpha() or (name in ('c','v','u') and re.match(r'\s*\{',t[j:])):
            a,j=args(t,j,1); ch=a[0].replace('\\i','i')
            s.emit(html.unescape(ch[:1]+ACC[name]+ch[1:]) if ch else ''); return j
        if s.p.user and name in s.p.user:
            nargs,body=s.p.user[name]; a,j=args(t,j,nargs)
            for k,x in enumerate(a): body=body.replace('#%d'%(k+1),x)
            s._text(body); return j
        if name in DECL:
            # a declaration up to the end of the enclosing group (the caller passes the group)
            s.wrap(DECL[name],t[j:]); return len(t)
        if name in WRAP:
            a,j=args(t,j,1); s.wrap(WRAP[name],a[0]); return j
        if name in DROP0: return j
        if name in DROP1:
            _,j=args(t,j,1,1) if name not in ('epsfxsize','vskip','setlength') else (None,j)
            if name in ('epsfxsize','vskip'):
                mm=re.match(r'\s*=?\s*[-\d.]+\s*\\?[A-Za-z]+',t[j:]); j+=mm.end() if mm else 0
            if name=='setlength': _,j=args(t,j,2)
            if name=='rule': _,j=args(t,j,1)
            return j
        if name in TEXT0:
            s.emit(TEXT0[name]); return j
        if name in ('textrm','textup','textnormal','mbox','text','makecell','ensuremath','centerline','hbox','textsf','emph*'):
            a,j=args(t,j,1)
            if name=='centerline': s.block([f'<div style="text-align:center">{s.inline(a[0])}</div>'])
            else: s._text(a[0])
            return j
        if name in ('makebox','framebox','fbox','parbox','raisebox','resizebox','scalebox','colorbox','textcolor','pbox'):
            if name=='raisebox': a,j=args(t,j,1); _,j=args(t,j,0,2); a,j=args(t,j,1)
            elif name in ('makebox','framebox'): _,j=args(t,j,0,2); a,j=args(t,j,1)
            elif name=='resizebox': a,j=args(t,j,3); a=a[2:]
            elif name in ('scalebox','parbox','colorbox','textcolor','pbox'): _,j=args(t,j,0,1); a,j=args(t,j,2); a=a[1:]
            else: a,j=args(t,j,1)
            x=s.inline(a[0])
            if name in ('framebox','fbox') and not s.p.md: x=f'<div style="display:inline-block; border:1px solid; padding:2px 6px; text-align:left">{x}</div>'
            s.emit(x); return j
        if name=='url' or name=='href':
            a,j=args(t,j,1 if name=='url' else 2)
            u=a[0].strip(); txt=a[-1].strip() if name=='href' else u
            full=u if re.match(r'[a-z]+:',u) else 'https://'+u
            s.emit(f'[{txt}]({full})' if s.p.md else f'<a href="{html.escape(full,quote=True)}">{html.escape(txt.replace(chr(92),""))}</a>'); return j
        if name in ('sfigref','figref','tabref'):
            a,j=args(t,j,1)
            if not a[0].strip(): s.p.figs.problems.append(f'{s.p.c}.{s.p.name}: empty \\{name}{{}}'); s.emit('Figure ??'); return j
            s.figref(a[0].strip()); return j
        if name=='ref':
            a,j=args(t,j,1)
            if t[max(0,i-7):i].rstrip('~ ').endswith('Figure'): s.out[-1]=('t',re.sub(r'Figure[~ ]*$','',s.out[-1][1])); s.figref(a[0])
            else: s.ref('chapterRef' if a[0].strip().endswith('-chapter') else 'sectionRef',a[0].strip())
            return j
        if name=='secref': a,j=args(t,j,1); s.ref('sectionRef',a[0],'Section '); return j
        if name=='chapref': a,j=args(t,j,1); s.ref('chapterRef',a[0],'Chapter '); return j
        if name=='pageref': a,j=args(t,j,1); s.ref('pageRef',a[0]); return j
        if name=='pgref': a,j=args(t,j,1); s.ref('pageRef',a[0],'page '); return j
        if name=='eqref':
            a,j=args(t,j,1); s.emit('Equation ('); s.ref('equationRef',a[0]); s.emit(')'); return j
        if name=='eqrefs':
            a,j=args(t,j,2); s.emit('Equations ('); s.ref('equationRef',a[0]); s.emit(') and ('); s.ref('equationRef',a[1]); s.emit(')'); return j
        if name=='exref': a,j=args(t,j,1); s.ref('exerciseRef',a[0].strip(),'Exercise '); return j
        if name=='exreff': a,j=args(t,j,2); s.ref('exerciseRef',f'{s.p.c}.{a[0].strip().upper()}','Exercise '); return j
        if name=='citex': a,j=args(t,j,2); s._text(a[0]); return j
        if name in ('citeA','cite','citep','citet'):
            _,j=args(t,j,0,1); a,j=args(t,j,1)
            for k,key in enumerate(a[0].split(',')):
                if k: s.emit(', ')
                s.p.refs.add(('paperRef',key.strip()))
                s.emit(key.strip() if s.p.md else f'<a class="paperRef" title="" href="">{key.strip()}</a>')
            return j
        if name=='nofunc':
            a,j=args(t,j,3); s.wrap('b','function'); s.emit(' '); s.wrap('sc',a[0]); s.emit('('); s._text(a[1]); s.emit(') '); s.wrap('b','returns'); s.emit(' '); s._text(a[2]); return j
        if name=='setcounter':
            a,j=args(t,j,2)
            if a[0].startswith('enum') and s.p.counters:
                s.p.counters[-1]=int(a[1])
            return j
        if name=='item': return j          # handled by the list environments
        if name in ('includegraphics','figboxnewstretch','figboxnew','twofigboxnewstretch','twofigboxnew',
                    'onebythreefigboxnewstretch','epsfbox','epsffile'):
            return s.images(name,t,j)
        if name in ('tikz','bayesNet'):
            if name=='bayesNet': a,j=args(t,j,1); code='\\bayesNet{'+a[0]+'}'
            else:
                o,j=opt(t,j); a,j=args(t,j,1); code='\\tikz'+(f'[{o}]' if o else '')+'{'+a[0]+'}'
            s.picture(code); return j
        if name=='scaption' or name=='caption': a,j=args(t,j,1); return j      # floats take their caption themselves
        if name in ('newcommand','renewcommand','def','tikzstyle','tikzset','newlength','settowidth'):
            return s.define(name,t,j)
        if name in ('hline','cline','toprule','midrule','bottomrule'): 
            if name=='cline': _,j=args(t,j,1)
            return j
        if name in ('noanswer',): return j
        if name=='verb':
            d=t[j]; k=t.index(d,j+1); s.emit(f'<code>{html.escape(t[j+1:k])}</code>'); return k+1
        if name in MATH0 or name in MATH1:
            # a math macro in text (\given, \pv ...): as math
            nargs=1 if name in MATH1 else 0; a,k=args(t,j,nargs)
            s.emit('$'+math(t[i:k],s.p.user)+'$'); return k
        s.p.figs.problems.append(f'{s.p.c}.{s.p.name}: unknown command \\{name}')
        s.emit(name); return j
    def define(s,name,t,j):
        if name=='def':
            m=re.match(r'\\([A-Za-z]+)((?:#\d)*)',t[j:]); k=j+m.end(); body,k=group(t,k)
            s.p.user[m.group(1)]=(len(m.group(2))//2,body); return k
        if name in ('newcommand','renewcommand'):
            m=re.match(r'\s*\{?\\([A-Za-z]+)\}?',t[j:]); k=j+m.end(); o,k=opt(t,k); body,k=group(t,t.index('{',k))
            s.p.user[m.group(1)]=(int(o) if o else 0,body); return k
        if name=='tikzstyle':
            k=t.find('\n',j); return len(t) if k<0 else k
        if name=='tikzset': a,j=args(t,j,1); return j
        if name in ('newlength',): a,j=args(t,j,1); return j
        if name=='settowidth': a,j=args(t,j,2); return j
        return j
    # ---- pictures and images
    def picture(s,code,label=None,width=None):
        name=s.p.picname(label)
        f=s.p.figs.tikz(code,name,s.p.preamble)
        if not f: s.emit('[figure]'); return
        s.img(f,label or name,width)
    def img(s,f,alt,width=None,height=None):
        st=f' style="width:{width}"' if width else f' style="height:{height}; max-width:100%"' if height else ' style="max-width:100%"'
        x=f'<img src="{SITE}{f}" alt="{alt}"{st}>' if not s.p.md else f'![{alt}]({SITE}{f})'
        s.emit(x)
    def images(s,name,t,j):
        if name=='includegraphics':
            o,j=opt(t,j); a,j=args(t,j,1); s.one(a[0],o); return j
        if name in ('epsfbox','epsffile'): a,j=args(t,j,1); s.one(a[0],None); return j
        if name=='figboxnew': a,j=args(t,j,1); s.one(a[0],None); return j
        if name=='figboxnewstretch': a,j=args(t,j,2); s.one(a[1],f'width={a[0]}\\linewidth'); return j
        if name in ('twofigboxnewstretch','onebythreefigboxnewstretch'):
            a,j=args(t,j,4)
            if name=='onebythreefigboxnewstretch':
                # \onebythreefigboxnewstretch{s}{f1}{f2}{f3}
                for f in a[1:]: s.one(f,f'width={a[0]}\\linewidth'); s.emit(' ')
            else:
                s.one(a[1],f'width={a[0]}\\linewidth'); s.emit(' '); s.one(a[3],f'width={a[2]}\\linewidth')
            return j
        if name=='twofigboxnew':
            a,j=args(t,j,2); s.one(a[0],'width=0.45\\linewidth'); s.emit(' '); s.one(a[1],'width=0.45\\linewidth'); return j
    def one(s,path,o):
        f=s.p.figs.source(path.strip())
        if not f: s.emit('[missing figure]'); return
        w=None
        if o:
            m=re.search(r'width\s*=\s*([\d.]*)\s*\\(linewidth|textwidth|columnwidth)',o)
            if m: w=f'{round(float(m.group(1) or 1)*100)}%'
            else:
                m=re.search(r'(width|height)\s*=\s*([\d.]+)\s*(in|cm|pt)',o)
                if m:
                    px=float(m.group(2))*{'in':96,'cm':37.8,'pt':1.33}[m.group(3)]
                    if m.group(1)=='width': w=f'{round(px)}px'
                    else: s.img(f,os.path.splitext(f)[0],height=f'{round(px)}px'); return
                m=re.search(r'scale\s*=\s*([\d.]+)',o)
                if m: w=f'{round(min(1,float(m.group(1))*2)*100)}%'
        s.img(f,os.path.splitext(f)[0],w)
    # ---- environments
    def env(s,name,t,j):
        e0,e1=env_end(t,name,j); body=t[j:e0]
        if name in ('enumerate','itemize','description','truefalse','enumerate*','itemize*','compactenum','compactitem'):
            s.listenv(name,body); return e1
        if name in ('tikzpicture','pgfpicture'):
            s.picture('\\begin{%s}%s\\end{%s}'%(name,body,name)); return e1
        if name in ('tabular','tabular*','tabularx','array') :
            s.table(name,body); return e1
        if name in ('center','centering','flushleft','flushright','minipage','quote','quotation','squote','multicols','em','small','footnotesize','noanswer','adjustbox','spacing'):
            if name=='minipage':
                _,k=args(body,0,0,1); a,k=args(body,k,1); body=body[k:]
                m=re.match(r'\s*([\d.]*)\s*\\(linewidth|textwidth|columnwidth)',a[0])
                m2=re.match(r'\s*([\d.]+)\s*(in|cm|pt)',a[0])
                w=f'{round(float(m.group(1) or 1)*100)}%' if m else f"{round(float(m2.group(1))*{'in':96,'cm':37.8,'pt':1.33}[m2.group(2)])}px" if m2 else '45%'
                sub=Conv(s.p); ch=sub.run(body)
                s.block([f'<div style="display:inline-block; vertical-align:top; width:{w}">']+render(ch,0)+['</div>']); return e1
            if name in ('multicols','adjustbox','spacing'): _,k=args(body,0,1); body=body[k:]
            if name=='em': s.wrap('i',body); return e1
            if name in ('quote','quotation','squote'):
                sub=Conv(s.p); ch=sub.run(body); s.block(['<blockquote>']+render(ch,0)+['</blockquote>']); return e1
            if name=='center':
                sub=Conv(s.p); ch=sub.run(body)
                s.block(['<div style="text-align:center">']+render(ch,0)+['</div>']); return e1
            s.par(); s._text(body); s.par(); return e1
        if name in ('equation','equation*','displaymath','align','align*','eqnarray','eqnarray*','gather','gather*','multline','multline*','formula'):
            b=body
            if name.startswith('eqnarray'):
                rows=[r.split('&') for r in split_top(b,'\\\\')]
                # a \lefteqn head goes at the left, the rows after it are indented
                head=any(len(r)==1 and '\\lefteqn' in r[0] for r in rows)
                b='\\\\'.join('&'+r[0].replace('\\lefteqn','') if len(r)==1 and '\\lefteqn' in r[0] else
                              r[0]+'&'+('\\quad ' if head else '')+r[1]+' '+'&'.join(r[2:]) if len(r)==3 else '&'.join(r) for r in rows)
                b='\\begin{aligned}'+b+'\\end{aligned}'
            elif name.startswith('align'): b='\\begin{aligned}'+b+'\\end{aligned}'
            elif name.startswith('gather') or name.startswith('multline'): b='\\begin{gathered}'+b+'\\end{gathered}'
            elif name=='formula': b='\\begin{array}{lll}'+b+'\\end{array}'
            b=b.replace('\\nonumber','').replace('\\notag','')
            s.display(b); return e1
        if name=='verbatim':
            s.block(['<pre>'+html.escape(body.strip('\n'))+'</pre>']); return e1
        if name in ('figure','figure*'):
            s.float(body); return e1
        s.p.figs.problems.append(f'{s.p.c}.{s.p.name}: unknown environment {name}')
        s._text(body); return e1
    def listenv(s,name,body):
        o,k=opt(body,0)
        if name=='truefalse':
            s.par(); s.emit('[<i>true</i> or <i>false</i>] '); s._text(body); s.par(); return
        if o is not None: body=body[k:]
        items=[]
        for m in re.finditer(r'\\item\b',body):
            # only the \item of this level
            pre=body[:m.start()]
            depth=len(re.findall(r'\\begin\{(?:enumerate|itemize|description)\}',pre))-len(re.findall(r'\\end\{(?:enumerate|itemize|description)\}',pre))
            if depth==0: items.append(m)
        s.p.counters.append(0)
        lines=[]
        if name.startswith('itemize') or name.startswith('compactitem'): lines.append('<ul>')
        for n,m in enumerate(items):
            end=items[n+1].start() if n+1<len(items) else len(body)
            seg=body[m.end():end]
            lab,kk=opt(seg,0)
            if lab is not None: seg=seg[kk:]
            s.p.counters[-1]+=1; num=s.p.counters[-1]
            sub=Conv(s.p); ch=sub.run(seg)
            if name.startswith('itemize') or name.startswith('compactitem'):
                inner=render(ch,1)
                head=(s.inline(lab)+' ') if lab else ''
                if inner: inner[0]='    '+head+inner[0].lstrip()
                # an item with its own label, even an empty one, has no bullet
                lines+=['  <li style="list-style:none">' if lab is not None else '  <li>']+inner+['  </li>']
                continue
            if name=='description':
                label=s.inline(lab or '').rstrip(':')+': '
            elif lab is not None: label=s.inline(lab)+' '
            elif o is not None: label=enumlabel(o,num)+' '
            else:
                # the levels of the book: 1., then (i), then A. (aima4e.sty
                # has a., (i), A.; the site keeps 1. for the first level)
                lev=len(s.p.counters)
                label=f'{num}.'.ljust(4) if lev==1 else f'({roman(num)}) ' if lev==2 else f'{chr(64+num)}. '
            if len(s.p.counters)>1: label='&emsp;'*(len(s.p.counters)-1)+label
            inner=render(ch,1)
            if not inner: inner=['']
            first=inner[0].lstrip()
            lines.append(label+first); lines+=inner[1:]
            if lines and not lines[-1].endswith('<br>') and lines[-1].strip() and not lines[-1].strip().startswith(('$$','<figure','</','<div','<table','<ul','<pre')): lines[-1]+='<br>'
            lines.append('')
        if name.startswith('itemize') or name.startswith('compactitem'): lines.append('</ul>')
        s.p.counters.pop()
        while lines and lines[-1]=='': lines.pop()
        s.block(lines)
    def table(s,name,body):
        if name=='tabular*': _,k=args(body,0,1); body=body[k:]
        _,k=args(body,0,0,1); spec,k=args(body,k,1); spec=spec[0]; body=body[k:]
        if name=='array':
            s.emit('$'+math('\\begin{array}{'+re.sub(r'@\{[^}]*\}','',spec)+'}'+body+'\\end{array}',s.p.user)+'$'); return
        cols=parse_spec(spec)
        rows=split_top(body,'\\\\')
        out=['<table style="border-collapse:collapse; margin:0.5em auto">']
        top=False; pending=[]; span={}
        parsed=[]
        for r in rows:
            r2=r; rule=False
            while True:
                m=re.match(r'\s*\\(hline|toprule|midrule|bottomrule|cline\{[^}]*\}|hhline\{[^}]*\})',r2)
                if not m: break
                rule=True; r2=r2[m.end():]
            parsed.append((rule,r2))
        for n,(rule,r) in enumerate(parsed):
            if not r.strip():
                if rule and out[-1]!=out[0]: out[-1]=out[-1].replace('<tr>','<tr style="border-bottom:1px solid">',1) if False else out[-1]
                if rule and n>0: s._mark_bottom(out)
                continue
            cells=split_top(r,'&'); tds=[]; ci=0
            for cell in cells:
                while ci in span and span[ci]>0: span[ci]-=1; ci+=1
                cs=1; al=cols[ci]['align'] if ci<len(cols) else 'left'; lb=cols[ci]['lb'] if ci<len(cols) else False
                rb=cols[ci]['rb'] if ci<len(cols) else False; rs=1
                m=re.match(r'\s*\\multicolumn\s*\{(\d+)\}\s*\{([^}]*)\}\s*',cell)
                if m:
                    cs=int(m.group(1)); sp=parse_spec(m.group(2)); g,_e=group(cell,m.end()); cell=g
                    if sp: al=sp[0]['align']; lb=sp[0]['lb']; rb=sp[0]['rb']
                m=re.match(r'\s*\\multirow\s*\{(\d+)\}\s*\{[^}]*\}\s*',cell)
                if m:
                    rs=int(m.group(1)); g,_e=group(cell,m.end()); cell=g
                    for q in range(cs): span[ci+q]=rs-1
                st=f'padding:2px 8px; text-align:{al}'
                if lb: st+='; border-left:1px solid'
                if rb or (ci+cs-1<len(cols) and cols[ci+cs-1]['rb']): st+='; border-right:1px solid'
                if rule: st+='; border-top:1px solid'
                x=s.inline(cell)
                tds.append(f'<td{" colspan=%d"%cs if cs>1 else ""}{" rowspan=%d"%rs if rs>1 else ""} style="{st}">{x}</td>')
                ci+=cs
            out.append('  <tr>'+''.join(tds)+'</tr>')
        out.append('</table>')
        s.block(out)
    def _mark_bottom(s,out):
        if len(out)>1 and out[-1].startswith('  <tr>'):
            out[-1]=re.sub(r'style="([^"]*)"',lambda m:'style="'+m.group(1)+('; border-bottom:1px solid' if 'border-bottom' not in m.group(1) else '')+'"',out[-1])
    def float(s,body):
        """a figure environment: images, or compiled when it holds pictures and layout"""
        cap=None; m=re.search(r'\\s?caption\s*\{',body)
        if m: cap,_e=group(body,m.end()-1); body=body[:m.start()]+body[_e:]
        cap=cap or (lambda m2: group(body,m2.end()-1)[0] if m2 else None)(re.search(r'\\scaption\s*\{',body))
        labels=re.findall(r'\\label\{([^}]*)\}',body); body=re.sub(r'\\label\{[^}]*\}','',body)
        body=re.sub(r'^\s*\[[^\]]*\]','',body)
        label=labels[0] if labels else None
        num=s.p.floats.get(label) if label else None
        lines=['<figure>' if not label else f'<figure id="{label}">']
        if re.search(r'\\begin\{(tikzpicture|minipage|multicols|tabular)|\\bayesNet|\\tikz\b|\\matrix',body) and re.search(r'\\begin\{tikzpicture|\\bayesNet|\\tikz\b|\\begin\{minipage|\\begin\{multicols',body):
            name=s.p.picname(label)
            f=s.p.figs.tikz(body,name,s.p.preamble)
            idt=''
            lines.append(f'  <img src="{SITE}{f}" alt="{label or name}"{idt} style="max-width:100%">' if f else '  [figure]')
        else:
            sub=Conv(s.p); ch=sub.run(body); x=s.p_render_inline(ch)
            x=re.sub(r'(<img [^>]*>)\s*',r'\1\n  ',x).strip()
            lines.append('  '+x)
        if cap is not None or num:
            c=s.inline(cap or '')
            head=f'Figure {num}: ' if num else ''
            lines.append(f'  <figcaption><center><b>{head}{c}</b></center></figcaption>')
        lines.append('</figure>')
        s.p.pending_floats.append(lines)
def enumlabel(o,n):
    import string
    for key,f in (('i',lambda n:roman(n)),('I',lambda n:roman(n).upper()),('a',lambda n:string.ascii_lowercase[n-1]),
                  ('A',lambda n:string.ascii_uppercase[n-1]),('1',lambda n:str(n))):
        if key in o:
            return o.replace(key,f(n),1)
    return o
def roman(n):
    return ['i','ii','iii','iv','v','vi','vii','viii','ix','x','xi','xii','xiii','xiv','xv'][n-1]
def parse_spec(spec):
    spec=re.sub(r'@\{[^}]*\}|!\{[^}]*\}|>\{[^}]*\}|<\{[^}]*\}','',spec)
    while True:
        m=re.search(r'\*\{(\d+)\}\{([^}]*)\}',spec)
        if not m: break
        spec=spec[:m.start()]+m.group(2)*int(m.group(1))+spec[m.end():]
    cols=[]; bar=False
    i=0
    while i<len(spec):
        c=spec[i]
        if c=='|':
            if cols and not bar: cols[-1]['rb']=True
            bar=True; i+=1; continue
        if c in 'lcrpmbX':
            if c in 'pmb' and i+1<len(spec) and spec[i+1]=='{': _x,i2=group(spec,i+1); i=i2-1
            cols.append(dict(align={'l':'left','c':'center','r':'right'}.get(c,'left'),lb=bar and not cols,rb=False))
            bar=False
        i+=1
    return cols
def render(ch,depth):
    """chunks -> lines, paragraphs ended by <br>, blocks on their own lines"""
    ind='    '*depth; lines=[]; cur=''
    def flush(br):
        nonlocal cur
        x=re.sub(r'\s+',' ',cur).strip()
        if x:
            lines.append(ind+x+('<br>' if br else '')); lines.append('')
        cur=''
    for c in ch:
        if c[0]=='t': cur+=c[1]
        elif c[0]=='P':
            flush(True)
        else:
            flush(True)
            if lines and lines[-1]!='': lines.append('')
            lines+=[(ind+l if l else '') for l in c[1]]; lines.append('')
    flush(False)
    while lines and lines[-1]=='': lines.pop()
    out=[]
    for l in lines:
        if l=='' and out and out[-1]=='': continue
        out.append(l)
    # a paragraph that ends a list item must not end in a dangling <br> before a block that closes
    return out

# ---------------------------------------------------------------- one latex file
def parse_file(path):
    raw=open(path).read()
    units=[]; last=0
    for m in re.finditer(r'^% name=(\S+) section=(\S+)(?: page=(\d+)\.(\d+))?[ \t]*$',raw,re.M):
        units.append(dict(text=raw[last:m.start()],name=m.group(1),section=m.group(2),
                          page=(int(m.group(3)),int(m.group(4))) if m.group(3) else None)); last=m.end()
    return units
def toplevel(t):
    """the parts of a unit outside the exercise: definitions and figure environments, and the exercise body"""
    t=strip_comments(t)
    m=re.search(r'\\begin\{exercise\}\{([^}]*)\}',t); e0,e1=env_end(t,'exercise',m.end())
    outside=t[:m.start()]; body=t[m.end():e0]
    floats=[]; defs=[]
    i=0
    while True:
        f=re.search(r'\\begin\{figure\*?\}',outside[i:])
        if not f: defs.append(outside[i:]); break
        a=i+f.start(); defs.append(outside[i:a])
        nm=re.match(r'\\begin\{(figure\*?)\}',outside[a:]).group(1)
        b0,b1=env_end(outside,nm,a+f.end()-f.start())
        floats.append(outside[a+len('\\begin{%s}'%nm):b0]); i=b1
    return '\n'.join(defs),floats,body
def collect_defs(defs,user,preamble):
    for m in re.finditer(r'\\(tikzstyle|tikzset|def|newcommand|renewcommand)\b',defs):
        j=m.end()
        if m.group(1)=='tikzstyle':
            k=defs.find('\n',j); preamble.append(defs[m.start():k if k>=0 else len(defs)])
        elif m.group(1)=='tikzset':
            g,k=group(defs,defs.index('{',j)); preamble.append(defs[m.start():k])
        else:
            if m.group(1)=='def':
                mm=re.match(r'\\([A-Za-z]+)((?:#\d)*)',defs[j:]); k=j+mm.end(); body,k=group(defs,k)
                user[mm.group(1)]=(len(mm.group(2))//2,body); nm=mm.group(1)
            else:
                mm=re.match(r'\s*\{?\\([A-Za-z]+)\}?',defs[j:]); k=j+mm.end(); o,k=opt(defs,k); body,k=group(defs,defs.index('{',k))
                user[mm.group(1)]=(int(o) if o else 0,body); nm=mm.group(1)
            src=defs[m.start():k]
            if m.group(1)=='renewcommand' and nm not in ('P',): src=src.replace('\\renewcommand','\\providecommand',1)
            preamble.append(src.replace('\\newcommand','\\providecommand',1) if m.group(1)=='newcommand' else src)

def final(lines):
    # display math alone between blank lines
    out=[]
    for l in lines:
        if l.strip().startswith('$$') and out and out[-1].strip(): out.append('')
        if out and out[-1].strip().startswith('$$') and l.strip(): out.append('')
        out.append(l)
    t='\n'.join(out).rstrip()
    t=re.sub(r'(<br>)+$','',t)
    return '\n\n'+t+'\n'

def convert_body(c,name,body,floats,user,preamble,figs,refs,owner):
    # number the figure environments of the page that have a caption or a label
    fl={}; n=0
    for f in floats+[m.group(0) for m in re.finditer(r'\\begin\{figure\*?\}.*?\\end\{figure\*?\}',body,re.S)]:
        if re.search(r'\\s?caption|\\label',f):
            n+=1
            for l in re.findall(r'\\label\{([^}]*)\}',f): fl[l]=n
    p=Page(c,name,user,'\n'.join(preamble),figs,refs,owner,fl); p.pending_floats=[]
    cv=Conv(p); ch=cv.run(body.strip())
    lines=render(ch,0)
    for f in floats:
        cv2=Conv(p); cv2.run(''); cv2.float(f)
    for fl_lines in p.pending_floats:
        lines+=['']+fl_lines
    return final(lines),p

def answer_markdown(c,name,body,user=None,first_figure=1):
    """an answer body -> Markdown with $ math (for answers/*.md); nothing is written.
    Its captioned figures are numbered from first_figure (after those of the question)."""
    body=strip_comments(body)
    fl={}; n=first_figure-1
    for f in re.findall(r'\\begin\{figure\*?\}.*?\\end\{figure\*?\}',body,re.S):
        if re.search(r'\\s?caption|\\label',f):
            n+=1
            for l in re.findall(r'\\label\{([^}]*)\}',f): fl[l]=n
    figs=Figures(True); p=Page(c,name,dict(user or {}),'',figs,set(),{},fl); p.pending_floats=[]; p.md=True
    lines=render(Conv(p).run(body.strip()),0)
    for x in p.pending_floats: lines+=['']+x
    t=re.sub(r'\n{3,}','\n\n','\n'.join(lines).replace('<br>','')).strip()+'\n'
    return md_lists(md_html_images(t))

def md_html_images(t):
    """marked does not read Markdown inside an HTML block: images there become <img>"""
    out=[]; depth=0
    for l in t.split('\n'):
        if depth>0: l=re.sub(r'!\[([^\]]*)\]\(([^)]*)\)',r'<img src="\2" alt="\1" style="max-width:100%">',l)
        depth+=l.count('<div')+l.count('<figure')-l.count('</div>')-l.count('</figure>')
        out.append(l)
    return '\n'.join(out)

def md_lists(t):
    """the parts of an answer as **a.**, **b.** (an indented line after them would be code),
    and the simple HTML lists as Markdown lists"""
    out=[]; inlist=False
    for l in t.split('\n'):
        m=re.match(r'(\d+|[a-z])\. +(.*)',l)
        if m:
            inlist=True; k=m.group(1)
            out.append('**%s.** %s'%(chr(96+int(k)) if k.isdigit() else k,m.group(2))); continue
        if inlist and l.startswith('    '): out.append(l[4:]); continue
        if l.strip() and not l.startswith(' '): inlist=False
        out.append(l)
    t=re.sub(r'(\*\*[a-z]\.\*\*) (<ul>|<table>)',r'\1\n\n\2','\n'.join(out))
    def ul(m):
        items=re.findall(r'<li>\s*(.*?)\s*</li>',m.group(0),re.S)
        if any('\n\n' in i or '<ul>' in i for i in items): return m.group(0)
        return '\n'.join(m.group(1)+'- '+re.sub(r'\s*\n\s*',' ',i) for i in items)
    return re.sub(r'(?m)^([ \t]*)<ul>\n.*?\n[ \t]*</ul>',ul,t,flags=re.S)

# ---------------------------------------------------------------- crossref
def load_aux(d):
    aux={}
    for f in glob.glob(os.path.join(d,'*.aux')):
        for m in re.finditer(r'\\newlabel\{([^}]*)\}\{\{([^}]*)\}\{([^}]*)\}',open(f).read()):
            aux.setdefault(m.group(1),(m.group(2),m.group(3)))
    return aux
def update_crossref(refs,urls,aux,problems):
    cf=os.path.join(R,'crossref.json'); raw=open(cf).read(); head,body=raw.split('---',2)[1:]
    data=json.loads(body); have={k:{e['label'] for e in v} for k,v in data.items()}
    add={}
    for kind,label in sorted(refs):
        if label in have.get(kind,()): continue
        if kind=='exerciseRef':
            if label in urls: add.setdefault(kind,[]).append(dict(label=label,value=label,link='{{site.baseurl}}'+urls[label]))
            else: problems.append(f'exercise {label} is not on the site')
            continue
        if kind=='paperRef': problems.append(f'paper {label} is not in crossref.json'); continue
        if label in aux:
            v=aux[label][1] if kind=='pageRef' else aux[label][0]
            add.setdefault(kind,[]).append(dict(label=label,value=v))
        else: problems.append(f'label {label} ({kind}) is not in crossref.json'+(' nor in the aux files' if aux else ''))
    for kind,es in add.items():
        sec=re.search(r'"%s":\s*\[(.*?)\n(\s*)\]'%kind,body,re.S)
        ind=re.search(r'\n(\s*)\{',sec.group(1)).group(1)
        new=sec.group(1)+',\n'+',\n'.join(ind+json.dumps(e,ensure_ascii=False) for e in es)
        body=body[:sec.start(1)]+new+body[sec.end(1):]
    json.loads(body)
    if add: open(cf,'w').write('---'+head+'---'+body)
    return sum(len(v) for v in add.values())

# ---------------------------------------------------------------- main
INDEX="""---
layout: exercise
title: Exercise {c}.{name}
permalink: /4e/{c}/{name}/
breadcrumb: {dir}
canonical_id: ch4e{c}ex{k}
---

{{% include mathjax_support %}}
<div id="hiddden">{{% include_relative question.md %}}</div>"""
def exercise_figures():
    t=open(os.path.join(R,'crossref.json')).read().split('---',2)[2]
    return {e['label']:e.get('value','') for e in json.loads(t).get('insideExerciseFigRef',[])}
def page_images():
    """label -> image of the figures that the 3rd-edition pages show with their label as id"""
    out={}
    for f in glob.glob(os.path.join(R,'markdown','[0-9]*','exercises','*','question.md')):
        for m in re.finditer(r'<img [^>]*>',open(f).read()):
            i=re.search(r'id="([^"]+)"',m.group(0)); src=re.search(r'src="([^"]+)"',m.group(0))
            if i and src: out.setdefault(i.group(1),src.group(1))
    return out
EXFIGS=exercise_figures(); PAGEIMGS=page_images()
def site_urls():
    urls={}
    for d in glob.glob(os.path.join(R,'markdown','4e-*-*','exercises','ex_*','index.md')):
        fm=open(d).read(); t=re.search(r'^title: Exercise (\S+)',fm,re.M); u=re.search(r'^permalink: (\S+)',fm,re.M)
        if t and u: urls[t.group(1)]=u.group(1)
    names=json.load(open(os.path.join(R,'tools','names4e.json')))
    perms={}
    for d in glob.glob(os.path.join(R,'markdown','[0-9]*-*','index.md')):
        perms[int(os.path.basename(os.path.dirname(d)).split('-')[0])]=re.search(r'permalink: *(/[^/]+/)',open(d).read()).group(1)
    for e in names:
        if e.get('c3') and e['name'] not in urls: urls[e['name']]=f"{perms[e['c3']]}ex_{e['n']}/"
    return urls
def main(argv):
    aux={}; keep='--keep-figures' in argv; stems=[]
    it=iter(argv)
    for a in it:
        if a=='--aux': aux=load_aux(next(it))
        elif not a.startswith('--'): stems.append(a)
    files=sorted(glob.glob(os.path.join(R,'latex','4e','*-exercises.tex')))
    if stems: files=[f for f in files if os.path.basename(f)[:-len('-exercises.tex')] in stems]
    else: files=[f for f in files if os.path.basename(f)[:-len('-exercises.tex')] not in HAND]
    changed=sorted(glob.glob(os.path.join(R,'latex','4e','changed','*-exercises.tex')))
    if stems: changed=[f for f in changed if os.path.basename(f)[:-len('-exercises.tex')] in stems]
    figs=Figures(keep); refs=set(); pages={}
    # which exercise each figure label belongs to, over all the files
    owner={}; parsed={}
    for f in files+changed:
        parsed[f]=parse_file(f)
        for u in parsed[f]:
            _d,fls,_b=toplevel(u['text'])
            for x in fls:
                for l in re.findall(r'\\label\{([^}]*)\}',x): owner[l]=u['name']
    for f in changed:
        user={}; preamble=[]
        for u in parsed[f]:
            c=int(u['name'].split('.')[0]); name=u['name'].split('.',1)[1]
            defs,fls,body=toplevel(u['text']); collect_defs(defs,user,preamble)
            mine={l for x in fls for l in re.findall(r'\\label\{([^}]*)\}',x)}
            ow={l:v for l,v in owner.items() if l not in mine}
            q,p=convert_body(c,name,body,fls,user,preamble,figs,refs,ow)
            c3,n3=u['page']; d=glob.glob(os.path.join(R,'markdown',f'{c3}-*','exercises',f'ex_{n3}'))
            assert len(d)==1,(u['name'],u['page'],d)
            open(os.path.join(d[0],'question4e.md'),'w').write(q); pages[u['name']+'@'+str(c3)]=d[0]
    for f in files:
        user={}; preamble=[]
        for k,u in enumerate(parsed[f],1):
            c=int(u['name'].split('.')[0]); name=u['name'].split('.',1)[1]
            defs,fls,body=toplevel(u['text']); collect_defs(defs,user,preamble)
            mine={l for x in fls for l in re.findall(r'\\label\{([^}]*)\}',x)}
            ow={l:v for l,v in owner.items() if l not in mine}
            q,p=convert_body(c,name,body,fls,user,preamble,figs,refs,ow)
            d=os.path.join(R,'markdown',chapdir(c),'exercises',f'ex_{k}'); os.makedirs(d,exist_ok=True)
            open(os.path.join(d,'question.md'),'w').write(q)
            open(os.path.join(d,'index.md'),'w').write(INDEX.format(c=c,name=name,dir=chapdir(c),k=k))
            pages[u['name']]=d
        # pages beyond the exercises of the file (an exercise removed from the latex)
        c=int(parsed[f][0]['name'].split('.')[0]); ed=os.path.join(R,'markdown',chapdir(c),'exercises')
        for x in os.listdir(ed):
            if int(x[3:])>len(parsed[f]): shutil.rmtree(os.path.join(ed,x)); print('removed',ed,x)
    urls=site_urls()
    nadd=update_crossref(refs,urls,aux,figs.problems)
    print(f'{len(pages)} pages, {len(set(figs.made))} figures, {nadd} labels added to crossref.json')
    for x in sorted(set(figs.problems)): print('problem:',x)
if __name__=='__main__': main(sys.argv[1:])
