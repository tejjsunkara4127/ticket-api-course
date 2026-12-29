import re,html,io
src=open('course/lessons-1.md',encoding='utf8').read()+'\n'+open('course/lessons-2.md',encoding='utf8').read()
e=lambda s:html.escape(s,quote=False)
def inl(s):
    keep=[]
    def k(m): keep.append('<code>'+e(m[1].replace('\\|','|'))+'</code>'); return f'\0{len(keep)-1}\0'
    s=e(re.sub(r'`([^`]+)`',k,s))
    s=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
    s=re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)',r'<a href="\2" target="_blank" rel="noopener">\1</a>',s)
    return re.sub(r'\0(\d+)\0',lambda m:keep[int(m[1])],s)
def conv(L):
    o=[];i=0;n=len(L)
    while i<n:
        l=L[i]
        if not l.strip(): i+=1
        elif l.startswith('```'):
            lang,_,name=l[3:].partition(' ');j=i+1
            while L[j]!='```': j+=1
            body='\n'.join(L[i+1:j])
            label=name or {'java':'Java','json':'JSON','xml':'pom.xml','sql':'SQL','text':'Text'}[lang]
            o.append(f'<figure class="code"><figcaption>{label}<button type="button" class="copy">Copy</button></figcaption><pre tabindex="0"><code>{e(body)}</code></pre></figure>');i=j+1
        elif l.startswith('+++ '):
            j=i+1
            while L[j]!='+++': j+=1
            o.append(f'<details class="reveal"><summary>{inl(l[4:])}</summary><div>{conv(L[i+1:j])}</div></details>');i=j+1
        elif l[:3] in('?? ','!! '):
            p=l[:3];r=[]
            while i<n and L[i].startswith(p):
                q,a=L[i][3:].split(' || ',1);r.append(f'<details><summary>{inl(q)}</summary><p>{inl(a)}</p></details>');i+=1
            o.append(f'<section class="{"check" if p[0]=="?" else "fix"}"><h3>{"Check yourself" if p[0]=="?" else "If something goes wrong"}</h3>{"".join(r)}</section>')
        elif l.startswith('## '): o.append(f'<h3>{inl(l[3:])}</h3>');i+=1
        elif l.startswith('|'):
            r=[]
            while i<n and L[i].startswith('|'): r.append([c.strip() for c in re.split(r'(?<!\\)\|',L[i])[1:-1]]);i+=1
            o.append('<div class="scroll"><table><thead><tr>'+''.join(f'<th>{inl(c)}</th>' for c in r[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{inl(c)}</td>' for c in x)+'</tr>' for x in r[2:])+'</tbody></table></div>')
        elif re.match(r'\d+\. |- ',l):
            t='ol' if l[0]!='-' else 'ul';pat=r'\d+\. ' if t=='ol' else r'- ';start=re.match(r'(\d+)',l);r=[]
            while i<n and re.match(pat,L[i]): r.append('<li>'+inl(re.sub('^'+pat,'',L[i]))+'</li>');i+=1
            o.append(f'<{t}>'+''.join(r)+f'</{t}>')
        else: o.append(f'<p>{inl(l)}</p>');i+=1
    return '\n'.join(o)
les=[]
fence=False;cur=None
for l in src.split('\n'):
    if l.startswith('```'): fence=not fence
    if l.startswith('# ') and not fence: cur=[l[2:],[]];les.append(cur)
    else: cur[1].append(l)
N=len(les)
arts='';nav=''
parts={1:'Get ready',5:'Java basics',9:'Build the API',14:'Make it real'}
for k,(t,L) in enumerate(les,1):
    if k in parts: nav+=f'<li class="part">{parts[k]}</li>'
    nav+=f'<li><a href="#lesson-{k}"><span class="n">{k}</span>{t}</a></li>'
    pv=f'<a href="#lesson-{k-1}">Previous</a>' if k>1 else '<a href="#start">Back to start</a>'
    nx=f'<a class="go" href="#lesson-{k+1}">Next: {les[k][0]}</a>' if k<N else '<a class="go" href="#start">Back to start</a>'
    arts+=f'<article id="lesson-{k}" data-t="{t}"><p class="where">Lesson {k} of {N}</p><h2>{t}</h2>{conv(L)}<label class="done"><input type="checkbox" id="done-{k}">I finished this lesson</label><nav class="pn" aria-label="Lesson {k}">{pv}{nx}</nav></article>\n'
out=open('course/shell.html',encoding='utf8').read().replace('%%NAV%%',nav).replace('%%ARTS%%',arts).replace('%%N%%',str(N))
open('course/index.html','w',encoding='utf8',newline='\n').write(out)
print(N,len(out)); 
txt=re.sub(r'<pre.*?</pre>|<code>.*?</code>','',arts,flags=re.S)
print('leftover markup:',re.findall(r'.{0,20}(?:\*\*|`|\+\+\+|\|\|).{0,20}',txt)[:5])
