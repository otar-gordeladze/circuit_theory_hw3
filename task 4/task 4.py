# e1 = 40
# j2 = 6

# r1 = 8
# r2 = 8
# r3 = 8
# r4 = 7
# r5 = 10
# r6 = 6
# r7 = 4
# r8 = 9
# r9 = 6
# r10 = 6
# r11 = 13
# r12 = 19

e1 = 20
j2 = 4

r1 = 1
r2 = 4
r3 = 6
r4 = 20
r5 = 17
r6 = 16
r7 = 18
r8 = 16
r9 = 17
r10 = 7
r11 = 15
r12 = 14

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

def vdiv(v, r1, r2):    # to output only first val x, _ = my_function()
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
    r10_ = parallel(r10, r11 + r12)
    r9_ = r9 + r10_
    r8_ = parallel(r8, r9_)
    r7_ = parallel(r7, r8_)
    r6_ = parallel(r6, r7_)
    r5_ = r6_ + r5
    r4_ = parallel(r5_, r4)
    r3_ = parallel(r3, r4_)

    E_j2 = j2 * r2
    I1 = (E_j2 + e1) / (r1 + r2 + r3_) 
    Uab = I1 * r3_

    R34_ = parallel(r3, r4)
    I34, I5 = curdiv(I1, R34_, r5_)
    I3, I4 = curdiv(I34, r3, r4)
    Uv,_ = vdiv(Uab, r6_, r5)
    I6 = (Uab - r5 * I5) / r6
    I7 = Uv / r7
    I8 = Uv / r8
    I9 = Uv / r9_

    I10, I11 = curdiv(I9, r10, r12 + r11)
    Ia = Uv / r7_
    
    P_cons = (I1 ** 2) * r3_
    r_eq = r3_ + r1 + r2
    P_src = (I1 ** 2) * r_eq


    print("Equivalent Resistance: ", r_eq)
    print("Uab: ", Uab)
    print("Uv: ", Uv)
    print("Current I1: ", I1)
    print("Current I3: ", I3)
    print("Current I4: ", I4)
    print("Current I5: ", I5)
    print("Current I6: ", I6)
    print("Current I7: ", I7)
    print("Current I8: ", I8)
    print("Current I9: ", I9)
    print("Current I10: ", I10)
    print("Current I11: ", I11)
    print("Current IA: ", Ia)
    print("Power AB: ", P_cons)
    print("Power E: ", P_src)

main()
    
