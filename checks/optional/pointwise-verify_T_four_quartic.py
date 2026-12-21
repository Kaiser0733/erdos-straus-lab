from collections import Counter

def check():
    R=128
    hist=Counter()
    for s in range(1,R,2):
        for b in range(0,R,2):
            for c in range(0,R,2):
                small=(b-c)%4==2  # x=1
                if small:
                    if b%4==2 and c%64:continue
                    if c%4==2 and b%16:continue
                elif b%4:continue
                inv=pow(b+c-s*s,-1,R)
                g=s*(c-b)*inv%R
                h=(b*c-pow(15,-1,R))*inv%R
                j=2*h-g*g;rho=15*g*j;sig=1+15*h*(h-g*g)
                if ((s-g)*sig+rho*(b-h-g*(s-g)))%R:continue
                z=15*(j+g*s-2*b)*(s*s-g*g)
                X=1+s+b;Y=1-s+c
                F=15*X*Y-16
                if small:
                    if z%4:continue
                    if F%128==112 or F%32==28:
                        hist['small, -F square']+=1;continue
                    assert z%16 and X%4==2 and F%8==4
                    u=-(X//2)*(z//(z&-z))%8
                    a=(z&-z).bit_length()  # 1+v_2(z)
                    v=-F//4
                    assert ((u-1)//2*((v-1)//2)+a*((v*v-1)//8))%2==0
                    hist['small, symbol']+=1
                else:
                    assert z%4==2
                    if X%4==2:u=-(X//2)*(z//2)%8
                    else:
                        assert Y%4==2
                        u=-15*(Y//2)*(z//2)%8
                    if u==1:hist['large, square']+=1;continue
                    assert F%32
                    v=(F&-F).bit_length()-1
                    assert ((u-1)//2*(((-F>>v)-1)//2)+v*((u*u-1)//8))%2==0
                    hist['large, symbol']+=1
    print(hist)

if __name__=='__main__':
    check()
