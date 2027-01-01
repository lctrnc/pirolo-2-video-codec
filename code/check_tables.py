# Compares the integer tables in pirolo2.cpp with the formulas of Section 3 of the paper. Run from the release folder.
import re,math
import numpy as np
s=open('code/pirolo2.cpp').read()
def T(n):return np.array([int(x) for x in re.search(r'T_'+n+r'\[\d+\]=\{([^}]*)\}',s)[1].split(',')])
def taps(n,f):
    x=np.arange(n)-(n/2-1)-f;w=np.where(abs(x)<n/2,np.sinc(x)*np.cos(np.pi*x/n),0);o=np.rint(64*w/w.sum()).astype(int);o[o.argmax()]+=64-o.sum();return o
p=(np.arange(4096)+.5)/4096;k=np.arange(256);d=0
for l in range(4):
    n=4<<l;c=np.sqrt(np.where(np.arange(n)>0,2/n,1/n));M=np.rint(1024*c[:,None]*np.cos(np.pi*np.outer(np.arange(n),2*np.arange(n)+1)/(2*n)));d=max(d,abs(T('DM').reshape(4,32,32)[l,:n,:n]-M).max())
R={'ln(p/(1-p))':abs(T('ST')-np.clip(np.rint(256*np.log(p/(1-p))),-2047,2047)).max(),'logistic':abs(T('SQ')-np.clip(np.rint(65536/(1+np.exp(-(np.arange(4096)-2048)/256))),24,65512)).max(),
'1/(k+1.6)':abs(T('DIVT')-(65536/(k+1.6)).astype(int)).max(),'luma filters':max(abs(taps(8,i/4)-T('LF')[8*i:8*i+8]).max() for i in range(4)),'chroma filters':max(abs(taps(4,i/8)-T('CF')[4*i:4*i+4]).max() for i in range(8)),'cosine transforms':d}
for n,v in R.items():print(f'{n:18s} largest difference {int(v)}')
q=np.arange(52);print('quantisation step   largest relative difference %.4f'%abs(np.array([40,45,51,57,64,72])[q%6]*2.0**(q//6)/64/2**((q-4)/6)-1).max())
