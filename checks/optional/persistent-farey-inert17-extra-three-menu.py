from math import gcd
M=4_084_080
r=2_681_449
rows=[('K2',63,34,68,0),('K1',63,34,17,2),('K2',1287,476,272,0)]
for j,(tag,s,B,d,e) in enumerate(rows):
 n=r+j*M
 h=(n+s)//4; slope=3*M//4
 assert (n+s)%4==0 and slope%s==0 and gcd(h,s)==1
 assert h%B==0 and slope%B==0 and (slope//B)%s==0
 assert d>0 and B*B%d==0
 H0=(h//B)%s
 t=d*pow(H0,e,s)%s
 assert (4*t+1)%s==0 if tag=='K1' else (t+h)%s==0
 print(j,n, h%s, h//B%s,t)
print('three exact positive distinct formula gates pass on r=2681449')

