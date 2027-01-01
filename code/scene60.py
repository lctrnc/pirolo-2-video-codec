# PSNR-Y de videos largos leyendo de a un cuadro; promedio de PSNR por cuadro y PSNR global
import numpy as np,sys,json,os,subprocess as sp
W,H=1920,818;F=W*H*3//2
def psnr(ref,leer):
    o=open(ref,'rb');e=[]
    while True:
        b=leer(F)
        if len(b)<F:break
        a=np.frombuffer(o.read(F),np.uint8)[:W*H].astype(np.int32);d=a-np.frombuffer(b,np.uint8)[:W*H];e.append(float((d*d).mean()))
    e=np.array(e);return len(e),round(float(10*np.log10(65025/e.mean())),3),round(float(np.mean(10*np.log10(65025/np.maximum(e,1e-3)))),3)
def video(f):
    p=sp.Popen(['ffmpeg','-v','error','-i',f,'-map','0:v','-f','rawvideo','-pix_fmt','yuv420p','-'],stdout=sp.PIPE,bufsize=F);r=psnr('s.yuv',lambda n:p.stdout.read(n));p.wait();return r
def peso(f):return sum(int(x) for x in sp.run(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=size','-of','csv=p=0',f],capture_output=True,text=True).stdout.replace(',',' ').split())
