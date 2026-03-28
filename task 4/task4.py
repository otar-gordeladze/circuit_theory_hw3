# j1 = 6.8
# j2 = 9
# e = 82.2

# r1 = 76.1
# r2 = 197.3
# r3 = 38.6

j1 = 4.4
j2 = 27.5
e = 15.1

r1 = 80.4
r2 = 292
r3 = 11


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
    ej1 = j1 * r1
    ej2 = j2 * r2
    i3 = (ej1 + ej2 + e) / (r1 + r2 + r3)
    i1 = j1 - i3
    i2 = j2 - i3
    p1 = (i1 ** 2) * r1
    p2 = (i2 ** 2) * r2
    p3 = (i3 ** 2) * r3




    print("Power P(1): ", p1)
    print("Power P(2): ", p2)
    print("Power P(3): ", p3)
    

main()