#This code only computes the lower bound, not confirmed terms.

def axis_cubes(a, b, c):

    total = 0

    for k in range(1, min(a, b, c)):

        total += (a-k)*(b-k)*(c-k)

    return total

def lower_bounds(N):

    lb = [0]*(N+1)

    for a in range(1, N+1):

        if a*a > N:

            break

        for b in range(a, N+1):

            if a*b > N:

                break

            for c in range(b, N+1):

                pts = a*b*c

                if pts > N:

                    break

                cubes = axis_cubes(a, b, c)

                if cubes > lb[pts]:

                    lb[pts] = cubes

    #Improve using known inequalities.

    changed = True

    while changed:

        changed = False

        # monotonicity

        for n in range(1, N):

            if lb[n] > lb[n+1]:

                lb[n+1] = lb[n]

                changed = True

        # a(n+4) >= a(n)+1

        for n in range(8, N-3):

            if lb[n]+1 > lb[n+4]:

                lb[n+4] = lb[n]+1

                changed = True

        m = 1

        while (m+1)**3 <= N:

            value = (m*(m+1)//2)**2

            if m >= 5:

                value += 1

            n = (m+1)**3

            if value > lb[n]:

                lb[n] = value

                changed = True

            m += 1

    return lb

N = 50

lb = lower_bounds(N)

print("n : lower bound")

for n in range(0, N+1):

    print(f"{n:3d} : {lb[n]}")
    
    
