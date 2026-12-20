import os,re
os.umask(18);n,=os.listdir('/input')
open(f'/output/{n[:-2]}out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open('/input/'+n).read())))))