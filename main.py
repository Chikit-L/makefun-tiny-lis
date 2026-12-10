from bisect import*
t=[]
for x in map(int,open('/input/sequence.txt').read().split()[1:]):i=bisect_left(t,x);t[i:i+1]=[x]
open('/output/answer.txt','w').write(str(len(t)))