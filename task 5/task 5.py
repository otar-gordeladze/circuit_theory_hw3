# j1 = 10
# e2 = 32
# e3 = 12
# e4 = 80
# j5 = 20
# j6 = 10
# e7 = 160

# r1 = 4
# r2 = 6
# r3 = 10
# r4 = 20
# r5 = 2
# r6 = 8
# r7 = 20

j1 = 35
e2 = 112
e3 = 42
e4 = 280
j5 = 70
j6 = 35
e7 = 560

r1 = 16
r2 = 24
r3 = 40
r4 = 80
r5 = 8
r6 = 32
r7 = 80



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

def vdiv(v, r1, r2):  #returns Vout for r1 and r2, returns tuple
    sum = r1 + r2               # to output only first val x, _ = my_function()
    v_o_r1 = (v * r1) / sum     # to output only second val _, x = my_function()
    v_o_r2 = (v * r2) / sum
    return v_o_r1, v_o_r2

def curdiv(i, r1, r2):  #takes total current and returns r1_current and r2_current
    sum = r1 + r2           # to output only first val x, _ = my_function()
    i1 = i * (r2 / sum)     # to output only second val _, x = my_function()
    i2 = i * (r1 / sum)
    return i1, i2


def main():
    r4__ = r1 + r2 + r3 + r4
    r7__ = r4 + r5 + r6 + r7
    ej1__ = j1 * r1
    ej5__ = j5 * r5
    ej6__ = j6 * r6
    j2__ = ((e4 - ej6__ - e7 + ej5__) * r4__ + (r4 * (ej1__ + e2 - e3 - e4))) / (r7__ * r4__ - r4 ** 2)
    v_eq = e7 + j2__ * r7
    r3__ = r1 + r2 + r3
    r4__ = parallel(r3__, r4)
    r6__ = r4__ + r6 + r5
    r_eq = parallel(r6__, r7)
    print("Equivalent Vsource: ", v_eq)
    print("Equivalent Resistance: ", r_eq)

main()