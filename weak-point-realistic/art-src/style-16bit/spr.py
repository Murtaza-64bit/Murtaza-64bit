import sys;sys.path.insert(0,'/home/user/Murtaza-64bit/weak-point-realistic/art-src')
O='/tmp/claude-0/s/491921565039/scratchpad/ex';sys.argv=['x',O]
import sheets as s,hero,small,json,ringer3 as r3
from concurrent.futures import ProcessPoolExecutor as P
if __name__=='__main__':
    m={}
    with P(4) as e:
        H=list(e.map(hero.frame,list(range(8))+[27,8,9,10]));C=list(e.map(s.job,[('c',x) for x in s.CR]));B=list(e.map(s.job,[('B',(0,0,0)),('P',(0,)),('P',(1,)),('P',(2,))]))
    for n,k in(('3',.156),('4',.124),('2',.208)):
        q=k/.131
        for a in(s.sheet('hero'+n,H,k,12,(hero.AX,hero.AY),(),12,(1,1,1),True),s.sheet('crab'+n,C,.1*q,14,(226,356),(),7),s.sheet('ring'+n,B[:1],.165*q,16,r3.C0,(),1),s.sheet('part'+n,B[1:],.175*q,14,(120,120),(),3)):m[a[0]]=a[1]
    json.dump(m,open(O+'/m.json','w'));print(m)
