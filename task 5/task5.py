# rw = 1.85
# e = 26.9

# r1 = 42.1
# r2 = 42.1
# r3 = 49.9
# r4 = 15.2
# r5 = 46.4
# r6 = 33.9

rw = 1.46
e = 236

r1 = 28.3
r2 = 28.3
r3 = 14.8
r4 = 44.3
r5 = 8.7
r6 = 25.9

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

def vdiv(v, r1, r2):           #returns Vout for r1 and r2, returns tuple
    total = r1 + r2            #to output only first val x, _ = my_function()
    v_o_r1 = (v * r1) / total  #to output only second val _, x = my_function()
    v_o_r2 = (v * r2) / total
    return v_o_r1, v_o_r2

def curdiv(i, r1, r2):         #takes total current and returns r1_current and r2_current
    total = r1 + r2            #to output only first val x, _ = my_function()
    i1 = i * (r2 / total)      #to output only second val _, x = my_function()
    i2 = i * (r1 / total)
    return i1, i2



def main():
    r14__ = parallel(r1, r4)
    r56__ = parallel(r5, r6)
    r3__ = parallel(r3, r56__)
    rv__ = r14__ + r3__
    r2__ = parallel(r2, rv__)
    i1 = e / (rw + r2__)
    i2, i14 = curdiv(i1, r2, rv__)
    i3, i4 = curdiv(i14, r3, r56__)
    v1 = i14 * r14__
    v2 = i4 * r56__


    print("Current I1: ", i1)
    print("Current I2: ", i2)
    print("Current I3: ", i3)
    print("Current I4: ", i4)
    print("U1: ", v1)
    print("U2: ", v2)

main()
