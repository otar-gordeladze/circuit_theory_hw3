# r1 = 39.2
# r2 = 18.1
# r3 = 17.5

# e1 = 26.4
# e3 = 109.3

# j = 24.7

r1 = 40.8
r2 = 40.1
r3 = 20.8

e1 = 37.2
e3 = 184.5

j = 49.7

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
    v = (j + (e1 / r1) + (e3 / r3)) / ( 1/r1 + 1/r2 + 1/r3)
    r23__ = parallel(r2, r3)
    
    # superpositon of E1
    v_1 = (e1 * r23__) / (r1 + r23__)
    i1_1 = (v_1 - e1) / r1
    i2_1 = v_1 / r2
    i3_1 = v_1 / r3
    
    # superposition of J
    r__ = 1 / (1/r1 + 1/r2 + 1/r3)
    v_2 =  j * r__ 
    i1_2 = v_2 / r1
    i2_2 = v_2 / r2
    i3_2 = v_2 / r3

    # superposition E3
    v_3 = (e3 / r3) / (1/r1 + 1/r2 + 1/r3)
    i1_3 = -(v_3 / r1)
    i2_3 = -(v_3 / r2)
    i3_3 = (e3 - v_3) / r3

    i1 = i1_1 + i1_2 + i1_3
    i2 = i2_1 + i2_2 + i2_3
    i3 = i3_1 + i3_2 + i3_3




    print("Current I1': ", i1_1)
    print("Current I2': ", i2_1)
    print("Current I3': ", i3_1)
    print("-----------------------")
    print("Current I1'': ", i1_2)
    print("Current I2'': ", i2_2)
    print("Current I3'': ", i3_2)
    print("-----------------------")
    print("Current I1''': ", i1_3)
    print("Current I2''': ", i2_3)
    print("Current I3''': ", i3_3)
    print("-----------------------")
    print("Current I1: ", i1)
    print("Current I2: ", i2)
    print("Current I3: ", i3)
    

main()