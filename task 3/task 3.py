# e1 = 37
# e2 = 30
# e3 = 30

# r1 = 8
# r2 = 6
# r3 = 10
# r4 = 3
# r5 = 6
# r6 = 10
# r7 = 13


e1 = 53
e2 = 27
e3 = 17

r1 = 8
r2 = 4
r3 = 6
r4 = 5
r5 = 2
r6 = 11
r7 = 9


def parallel(a, b):
    return (a*b)/(a+b)

def star_delta(r1, r2, r3):
    ra = r1 + r2 + (r1*r2)/r3
    rb = r2 + r3 + (r2*r3)/r1
    rc = r1 + r3 + (r1*r3)/r2
    return ra, rb, rc

def delta_star(ra, rb, rc):
    s = ra + rb + rc
    r1 = (ra*rb)/s
    r2 = (rb*rc)/s
    r3 = (ra*rc)/s
    return r1, r2, r3

def vdiv(v, r1, r2):
    total = r1 + r2
    v_o_r1 = (v * r1) / total
    v_o_r2 = (v * r2) / total
    return v_o_r1, v_o_r2

def curdiv(i, r1, r2):
    total = r1 + r2
    i1 = i * (r2 / total)
    i2 = i * (r1 / total)
    return i1, i2


def main():

    ja3 = 0
    ja1__ = e1 / (r1 + r4 + r5)
    ja2__ = e2 / (r2 + r6 + r7)
    u_ab__ = -ja1__ * r4 + e3 + ja2__ * r6
    
    print("Ampere metre 1: ", ja1__)
    print("Ampere metre 2: ", ja2__)
    print("Ampere metre 3: ", ja3)
    print("V(AB): ", u_ab__)

main()