# u5 = 103

# r1 = 6
# r2 = 12
# r3 = 14
# r4 = 15
# r5 = 8
# r6 = 8
# r7 = 9

u5 = 52

r1 = 6
r2 = 19
r3 = 11
r4 = 10
r5 = 6
r6 = 7
r7 = 19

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

    i1 = u5 / r5
    r_cd = parallel(r2, r3 + r4)
    u_cd = i1 * r_cd
    r_ef = parallel(r6, r7)
    u_ef = i1 * r_ef
    r_eq = r1 + r_ef + r_cd + r5
    u_ab = i1 * r_eq
    p_ab = i1 * u_ab
    p_cd = i1 * u_cd
    p_ef = i1 * u_ef

    
    print("R Equivalent: ", r_eq)
    print("U(AB): ", u_ab)
    print("U(EF): ", u_ef)
    print("V(CD): ", u_cd)
    print("I(1): ", i1)
    print("P(AB): ", p_ab)
    print("P(CD): ", p_cd)
    print("P(EF): ", p_ef)


main()