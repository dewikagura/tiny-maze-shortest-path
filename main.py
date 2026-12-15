from glob import*
f=glob('/input/*')[0];t=open(f,'rb');o=open(f.replace('in','out'),'w')
for _ in[1]*int(next(t)):
 r,c=map(int,next(t).split());c+=1;g=b'#'*c+b''.join(next(t)for _ in[0]*r)+b'#'*c;v=q={g.find(83)};b=g.find(69);d=0
 while q and b not in q:q={j for x in q for j in(x-1,x+1,x-c,x+c)if g[j]>35}-v;v|=q;d+=1
 o.write(f'{d if q else-1}\n')