import re
import glob
f=glob.glob('/input/*')[0]
t=sum(map(int,re.findall(r'took=(\d+)ms',open(f).read())))
open(f.replace('/in','/out',1)[:-3]+'.out','w').write(f'{t}')
