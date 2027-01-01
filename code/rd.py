# Encodes each clip at several qualities with the four codecs and measures size and PSNR. Needs ./pirolo, ./x4 (x264_reference.cpp) and ffmpeg with x265 and SVT-AV1.
import numpy as np,subprocess as sp,sys,os,json,math,tempfile
from concurrent.futures import ThreadPoolExecutor
from scipy.interpolate import PchipInterpolator as P
X='clips/'  # folder with the raw YUV clips
C={'Vigilancia':(X+'surveillance.yuv',768,576,97),'Ciudad':(X+'city.yuv',1280,720,49),'Juego':(X+'game.yuv',1280,720,97),'Fija':(X+'fixed.yuv',768,432,57),'Tormenta':(X+'storm.yuv',640,360,48),'Auto':(X+'car.yuv',1280,720,49),'Peatones':(X+'pedestrians.yuv',1280,720,49)}
def medir(a,b,W,H):
    L=W*H;a=a.reshape(-1,L*3//2);b=b.reshape(-1,L*3//2);assert a.shape==b.shape,(a.shape,b.shape)
    m=lambda s:10*np.log10(65025/max(np.mean([((x[s].astype(np.int32)-y[s])**2).mean() for x,y in zip(a,b)]),1e-9))
    y,u,v=m(slice(0,L)),m(slice(L,L*5//4)),m(slice(L*5//4,None));return y,(6*y+u+v)/8
def corre(cod,cl,q,exe='./pirolo',env={}):
    f,W,H,n=C[cl];d=tempfile.mkdtemp();src=d+'/s.yuv';F=W*H*3//2
    with open(f,'rb') as g:raw=g.read(F*n)
    open(src,'wb').write(raw);n=len(raw)//F;o=d+'/o.yuv'
    if cod=='P2':
        r=sp.run([exe,'e',src,str(W),str(H),str(q),d+'/a',d+'/r'],capture_output=True,text=True,env={**os.environ,**env});assert r.returncode==0,(cl,q,r.returncode,r.stderr[-200:])
        r2=sp.run([exe,'d',d+'/a',o],capture_output=True,text=True,env={**os.environ,**env});assert r2.returncode==0;assert open(o,'rb').read()==open(d+'/r','rb').read(),'difieren'
        by=os.path.getsize(d+'/a');t=float(r.stdout.split()[2])
    elif cod=='x264':
        r=sp.run(['./x4',src,str(W),str(H),str(q),env.get('pr','slow'),d+'/a.264'],capture_output=True,text=True);by=os.path.getsize(d+'/a.264');t=0;sp.run(f'ffmpeg -v error -y -i {d}/a.264 -pix_fmt yuv420p -f rawvideo {o}',shell=True,check=True)
    else:
        a={'x265':f'-c:v libx265 -preset slow -tune psnr -x265-params log-level=error:keyint=-1 -crf {q}','AV1':f'-c:v libsvtav1 -preset 4 -g 600 -svtav1-params tune=1 -crf {q}'}[cod]
        r=sp.run(f'ffmpeg -v error -y -f rawvideo -pix_fmt yuv420p -s {W}x{H} -r 60 -i {src} {a} {d}/a.mkv',shell=True,capture_output=True,text=True);assert r.returncode==0,r.stderr
        if 'sandbox' in r.stderr:print('AVISO',r.stderr[:200])
        by=sum(int(x) for x in sp.run(f'ffprobe -v error -show_entries packet=size -of csv=p=0 {d}/a.mkv',shell=True,capture_output=True,text=True).stdout.replace(',',' ').split());t=0;sp.run(f'ffmpeg -v error -y -i {d}/a.mkv -pix_fmt yuv420p -f rawvideo {o}',shell=True,check=True)
    y,z=medir(np.frombuffer(raw,np.uint8),np.fromfile(o,np.uint8),W,H);sp.run(['rm','-r',d]);return by/n,y,z,t
def bd(A,B,k=1):
    A=sorted((p[k],math.log(p[0])) for p in A);B=sorted((p[k],math.log(p[0])) for p in B);lo=max(A[0][0],B[0][0]);hi=min(A[-1][0],B[-1][0])
    if hi-lo<1:return float('nan')
    x=np.linspace(lo,hi,100);return 100*(math.exp(np.mean(P(*zip(*A))(x)-P(*zip(*B))(x)))-1)
Q={'P2':(22,27,32,37),'x264':(17,21,25,29,33),'x265':(17,21,25,29,33),'AV1':(18,26,35,45,55)}
def tanda(cod,cls=C,**k):
    J=[(c,q) for c in cls for q in Q[cod]]
    with ThreadPoolExecutor(2) as ex:R=list(ex.map(lambda z:corre(cod,*z,**k),J))
    o={}
    for (c,q),r in zip(J,R):o.setdefault(c,[]).append(r)
    return o
if __name__=='__main__':
    for cod in Q:json.dump(tanda(cod),open(f'{cod}.json','w'))
