uab = 63

r1 = 14
r2 = 12
r3 = 16
r4 = 15
r5 = 7
r6 = 18
r7 = 17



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
    r12_ = parallel(r1, r2)
    r56y, r67y, r57y = delta_star(r5, r6, r7)
    r357_ = r3 + r57y
    r467_ = r4 + r67y
    r_p_ = parallel(r357_, r467_)
    r_ab_ = r12_ + r_p_ + r56y

    I = uab / r_ab_
    u_ac = I * r12_
    u_cb = I * (r_p_ + r56y)
    u_diamond = I * r_p_
    I3 = u_diamond / (r357_)
    I4 = u_diamond / (r467_)

    u_r6 = u_diamond - I3 * r3
    u_r5 = u_diamond - I4 * r4

    I5 = u_r5 / r5
    I6 = u_r6 / r6

    I1 = u_ac / r1
    I2 = u_ac / r2

    I7 = I3 - I5
    p_ab = I * uab

    print("Equivalent Resistance: ", )

    print("Current I: ", I)
    print("Current I1: ", I1)
    print("Current I2: ", I2)
    print("Current I3: ", I3)
    print("Current I4: ", I4)
    print("Current I5: ", I5)
    print("Current I6: ", I6)
    print("Current I7: ", I7)
    print("U(AC): ", u_ac)
    print("U(CB): ", u_cb)
    print("P(AB): ", p_ab)



main()