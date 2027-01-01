"""Show on the page the figures a question cites: after the paragraph of the
first reference to a figure (a crossref link of class insideBookFigRef or
insideExercise(s)FigRef), add the image with its number as caption, unless
the question already shows it. The image is the file of the link, else
figures/<label>.*, else the figure of the exercise that defines the label;
a book figure with no file keeps only its link. Run it after
tools/tex2site.py; it can be run again, since it first removes the figures
it added.

usage: python3 tools/inline_figures.py [question.md ...]   (default: every
question.md and question4e.md)"""
import os,re,sys,glob
R=os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
SITE='https://aimacode.github.io/aima-exercises/figures/'
REF=re.compile(r'<a class\s*=\s*"(insideBookFigRef|insideExercisesFigRef|insideExerciseFigRef)"([^>]*)>\s*([^<]*?)\s*</a>')
ADDED=re.compile(r'\n\n<figure class="citedfig"[^>]*>.*?</figure>',re.S)
IMG=re.compile(r'<img [^>]*src="([^"]*)"[^>]*>')

def defining_images():
    """label -> image URL, from the <img id=label> and <figure id=label> of all questions"""
    out={}
    for f in glob.glob(os.path.join(R,'markdown','*','exercises','*','question.md')):
        t=ADDED.sub('',open(f).read())
        for m in re.finditer(r'<img [^>]*>',t):
            i=re.search(r'id="([^"]+)"',m.group(0)); s=re.search(r'src="([^"]+)"',m.group(0))
            if i and s: out.setdefault(i.group(1),s.group(1))
        for m in re.finditer(r'<figure id="([^"]+)">(.*?)</figure>',t,re.S):
            s=IMG.search(m.group(2))
            if s: out.setdefault(m.group(1),s.group(1))
    return out

def image_of(label,attrs,defs):
    h=re.search(r'href="([^"]*)"',attrs)
    if h and 'figures/' in h.group(1): return SITE+h.group(1).split('figures/')[1]
    for ext in ('.svg','.png','.jpg'):
        if os.path.exists(os.path.join(R,'figures',label+ext)): return SITE+label+ext
    return defs.get(label)

def inline(t,defs):
    t=ADDED.sub('',t)
    shown={os.path.basename(s) for s in IMG.findall(t)}
    blocks=re.split(r'(\n[ \t]*\n)',t)      # paragraphs, and the separators at odd indices
    done=set()
    for k in range(0,len(blocks),2):
        figs=[]
        for m in REF.finditer(blocks[k]):
            cls,attrs,label=m.groups()
            src=image_of(label,attrs,defs)
            if not src or label in done or os.path.basename(src) in shown: continue
            done.add(label); shown.add(os.path.basename(src))
            # pseudocode is text: it takes the whole width, to stay readable
            width='100%' if label.endswith('-algorithm') else '70%'
            figs.append(f'<figure class="citedfig" style="text-align:center">\n'
                        f'  <img src="{src}" alt="{label}" style="max-width:{width}">\n'
                        f'  <figcaption><small>Figure <a class="{cls}" href="{src}">{label}</a></small></figcaption>\n'
                        f'</figure>')
        if figs:
            # a sentence that goes on into a display keeps its display:
            # the figures go after it
            at=k
            if k+2<len(blocks) and blocks[k+2].lstrip().startswith('$$') \
               and not re.search(r'[.?!:)]["\u201d]?(<br>)?$',blocks[k].rstrip()): at=k+2
            end=re.search(r'\s*$',blocks[at]).start()
            blocks[at]=blocks[at][:end]+''.join('\n\n'+f for f in figs)+blocks[at][end:]
    return ''.join(blocks)

def main(argv):
    files=argv or sorted(glob.glob(os.path.join(R,'markdown','*','exercises','*','question*.md')))
    defs=defining_images(); n=0
    for f in files:
        t=open(f).read(); u=inline(t,defs)
        if u!=t: open(f,'w').write(u); n+=1
    print(n,'questions changed')

if __name__=='__main__': main(sys.argv[1:])
