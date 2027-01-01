# Builds the browser player. Run inside player/:  pip install ziglang ; python3 build.py
# 1) code/pirolo2.cpp -> dec.wasm   2) dec.wasm + template.html -> one self-contained page
import json,os
import base64,gzip,subprocess as sp,sys
s=open('../code/pirolo2.cpp').read()
s='#define SIN_TRAMOS\n'+s
s=s.replace('#include <unistd.h>\n#include <sys/wait.h>','''struct MF{std::vector<unsigned char>*b;size_t p;};static std::vector<unsigned char> g_in,g_out;
static MF*mfopen(const char*,const char*m){return new MF{m[0]=='r'?&g_in:&g_out,0};}
static size_t mfread(void*d,size_t a,size_t n,MF*f){size_t k=std::min(n*a,f->b->size()-f->p)/a;memcpy(d,f->b->data()+f->p,k*a);f->p+=k*a;return k;}
static size_t mfwrite(const void*d,size_t a,size_t n,MF*f){auto*q=(const unsigned char*)d;f->b->insert(f->b->end(),q,q+a*n);return n;}
static int mfclose(MF*f){delete f;return 0;}
#define FILE MF
#define fopen mfopen
#define fread mfread
#define fwrite mfwrite
#define fclose mfclose
#define printf(...) 0
#define fprintf(...) 0
#define fflush(x) 0
#define pipe(x) 1
#define fork() -1
#define waitpid(a,b,c) 0
#define _exit(x) abort()
#define read(a,b,c) 0
#define write(a,b,c) 0
#define close(x) 0
#define fseeko(a,b,c) 0
extern "C" __attribute__((import_module("pirolo"),import_name("cuadro"))) void js_cuadro(const unsigned char*,int);
#define setenv(a,b,c) 0
''')
a='for(auto&x:sal)fwrite(x.data(),1,x.size(),f);';assert s.count(a)==1;s=s.replace(a,'for(auto&x:sal){js_cuadro(x.data(),x.size());vector<u8>().swap(x);}')
assert '#include <unistd.h>' not in s and s.count('int uno(int c,char**v){')==1;s=s.replace('int uno(int c,char**v){','static int p2main(int c,char**v){')+'''
#define EX(n) extern "C" __attribute__((export_name(n)))
EX("entrada") unsigned char*entrada(int n){g_in.resize(n);return g_in.data();}
EX("decodifica") int decodifica(int modo){char a[]="p2",b[]="d",c[]="i",d[]="o",e[2]={(char)('0'+modo),0};char*v[]={a,b,c,d,e};g_out.clear();return p2main(5,v);}
'''
open('dec.cpp','w').write(s)
r=sp.run([sys.executable,'-m','ziglang','c++','-target','wasm32-wasi','-mexec-model=reactor','-O3','-msimd128','-fno-exceptions','-std=c++17','-w','-s','-Wl,--stack,8388608','dec.cpp','-o','dec.wasm'],capture_output=True,text=True);print(r.stderr[-1500:],r.returncode)

b=lambda x:base64.b64encode(x).decode();L=lambda f:open(f,'rb').read()
def arma(o,p2,nom,pie,h264=None,hpeso=0,son=None):
    D=dict(wasm=b(gzip.compress(L('dec.wasm'),9)),p2=b(L(p2)) if p2 else None,nom=nom,pie=pie,h264=b(L(h264)) if h264 else None,hpeso=hpeso,son=b(L(son)) if son else None)
    open(o,'w').write(open('template.html').read().replace('@@DATOS@@',json.dumps(D,ensure_ascii=False).replace('</','<\\/')));print(o,os.path.getsize(o)/1e6,'MB')

if __name__=="__main__":arma('Reproductor_Pirolo.html',None,'','Pirolo 2.0 v1.0')
