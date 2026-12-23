"""Trace a PNG into layered colour shapes. trace.py out.svg... : used for emojis that were painted as pixels."""
import vtracer,sys,os,re,numpy as np
from PIL import Image,ImageFilter
def trace(src,dst,K=56,prec=8,diff=0,sp=5):
    I=Image.open(src).convert('RGBA'); im=np.array(I); a=im[...,3]; rgb=I.convert('RGB').filter(ImageFilter.MedianFilter(5)); m=a>127
    px=np.array(rgb)[m].astype(np.float32); from scipy.cluster.vq import kmeans2; from scipy.spatial import cKDTree
    rs=np.random.RandomState(1); C,_=kmeans2(px[rs.choice(len(px),12000)]*[.55,.75,.35],K,seed=2,minit='++',iter=14); C=C[~np.isnan(C[:,0])]; q=(C/[.55,.75,.35])[cKDTree(C).query(px*[.55,.75,.35])[1]]
    im[...]=0; im[m,:3]=np.clip(q+.5,0,255).astype('uint8'); im[m,3]=255
    c=vtracer.Config(filter_speckle=sp,color_precision=prec,layer_difference=diff,path_precision=1); open(dst,'w').write(c.convert_pixels(im.tobytes(),im.shape[1],im.shape[0]))
    s=open(dst).read(); n=os.path.basename(dst)[:-4]; b=s[s.index('<path'):s.rindex('</svg>')]
    open(dst,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">\n<title>{n.replace("-"," ")}</title>\n<g id="traced-shapes">\n{b}</g>\n</svg>\n'); return len(re.findall('<path',b))
if __name__=='__main__':
    os.makedirs(sys.argv[2],exist_ok=True)
    for n in sys.argv[3:]: print(n,trace(f'{sys.argv[1]}/{n}.png',f'{sys.argv[2]}/{n}.svg'),os.path.getsize(f'{sys.argv[2]}/{n}.svg')//1024,'KB')
