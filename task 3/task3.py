# e1 = 24.7
# e2 = 71.1
# j3 = 1.1
# j4 = 6.5

# r1 = 16.2
# r2 = 9.7
# r3 = 47.6
# r4 = 41.7
# r5 = 43.9
# r6 = 68
# r7 = 168.9

e1 = 26.6
e2 = 25.1
j3 = 4.6
j4 = 7.3

r1 = 11.6
r2 = 20.1
r3 = 49.8
r4 = 48.7
r5 = 33.7
r6 = 97.3
r7 = 67.3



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
    r12__ = parallel(r1, r2)
    r567__ = parallel(r5, parallel(r6, r7))
    r3__ = r12__ + r567__ + r4
    rv__ = r3 + r567__ + r4
    r1__ = parallel(r2, rv__)
    i_r1 = e1 / (r1 + r1__)
    i_x1, _ = curdiv(i_r1, rv__, r2)
    r2__ = parallel(r1, rv__)
    i_r2 = e2 / (r2 + r2__)
    i_x2, _ = curdiv(i_r2, rv__, r1)
    i_x3, _ = curdiv(-j3, r3, r3__)
    r4__ = r12__ + r567__ + r3
    _ , i_x4 = curdiv(-j4, r4, r4__)
    i_x = i_x1 + i_x2 + i_x3 + i_x4


    print("Current Ix': ", i_x1)
    print("Current Ix'': ", i_x2)
    print("Current Ix''': ", i_x3)
    print("Current Ix'''': ", i_x4)
    print("Current Ix: ", i_x)

main()