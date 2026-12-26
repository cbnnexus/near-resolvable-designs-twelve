"""Reconstruct and check all thirty-seven near-resolvable designs. Python 3.10+."""
from collections import Counter
from itertools import combinations, permutations, product
from struct import Struct

PRINTED = (7,11,12,18,21,22,32,42,57,60,68,72,87,88,90,92,95,116,120,
           128,132,136,143,144,153,164,192,204,205,215,228,240,267,270,284,522,524)

def need(test, message):
    if not test:
        raise ValueError(message)

def scan(v, rounds, simple=False):
    """Labels 0..v-1. Each round may occur in any order. Count blocks as sets."""
    need(type(v) is int and 13 <= v <= 65536 and v % 12 == 1, 'order')
    pack = Struct('<12H').pack
    freq = Counter()
    counts = [bytearray(x) for x in range(v)]   # counts[larger][smaller]
    all_points = set(range(v))
    resting = set()
    for number, rd in enumerate(rounds):
        need(number < v and len(rd) == (v-1)//12, 'round size')
        seen = set()
        for b in rd:
            need(len(b) == 12, 'block size')
            for x in b:
                if type(x) is not int or not 0 <= x < v:
                    raise ValueError('label')
                if x in seen:
                    raise ValueError('plays twice')
                seen.add(x)
            key = sorted(b)
            freq[pack(*key)] += 1
            for x,y in combinations(key,2):
                counts[y][x] += 1  # byte overflow also fails closed
        (absent,) = all_points - seen
        need(absent not in resting, 'bye repeated')
        resting.add(absent)
    need(resting == all_points, 'byes')
    for y,line in enumerate(counts):
        if line != b'\x0b'*y:
            x = next(x for x,c in enumerate(line) if c != 11)
            raise ValueError(f'pair {x},{y} count {line[x]}')
    hist = dict(sorted(Counter(freq.values()).items()))
    need(not simple or set(hist) == {1}, 'simplicity')
    return hist

def base():
    data = {'v': 85, 'E': 0, 'fixed_orbit_elems': [26, 66, 48, 36, 79, 60, 37, 81, 57], 'moving_blocks': [[34, 77, 45, 13, 1, 17, 40, 18, 3, 32, 83, 25], [67, 74, 9, 22, 24, 82, 63, 78, 54, 49, 53, 33]]}
    G = list(product(range(2),range(2),range(3),range(7)))
    id_of = {g:i for i,g in enumerate(G)}
    def op(i,j,sign=1):
        if i==84:
            return 84
        return id_of[tuple((a+sign*b)%n for a,b,n in zip(G[i],G[j],(2,2,3,7)))]
    def psi(i):
        if i==84:
            return 84
        a,b,c,d = G[i]
        return id_of[b,a^b,c,2*d%7]
    need(all(psi(psi(psi(i)))==i for i in range(85)) and psi(1)!=1, 'order 3')
    seed = [[84,7,14]+data['fixed_orbit_elems']]
    need(set(map(psi,seed[0])) == set(seed[0]), 'fixed block')
    for b in data['moving_blocks']:
        for _ in range(3):
            seed.append(b)
            b = list(map(psi,b))
    need(all(type(x) is int for b in seed for x in b) and
         sorted(sum(seed,[]))==list(range(1,85)), 'starter partition')
    delta = Counter(op(i,j,-1) for b in seed for i,j in permutations(b,2) if max(i,j)<84)
    need(delta=={i:10 if i%7==0 else 11 for i in range(1,84)}, 'starter differences')
    print('starter: 11 differences x10, 72 x11, infinity degree 11')
    rows = [[[op(i,j) for i in b] for b in seed] for j in range(84)]
    rows.append([list(range(a,84,7)) for a in range(7)])
    return rows

def base145():
    data = {'fix_inf_elems': [96, 80, 25, 20, 92, 74, 103, 68, 57], 'fixed_blocks': [[78, 26, 97, 12, 139, 41, 106, 69, 62, 6, 8, 7], [107, 70, 60, 24, 98, 79, 86, 120, 130, 27, 45, 108]], 'moving_blocks': [[77, 132, 10, 52, 73, 88, 141, 46, 75, 122, 115, 81], [13, 23, 42, 49, 48, 63, 125, 47, 111, 72, 36, 100], [59, 66, 138, 43, 83, 84, 105, 4, 137, 127, 51, 101]]}
    dims = (4,4,3,3)
    G = list(product(*map(range,dims)))
    id_of = {g:i for i,g in enumerate(G)}
    def op(i,j,sign=1):
        if i==144:
            return 144
        return id_of[tuple((a+sign*b)%n for a,b,n in zip(G[i],G[j],dims))]
    def psi(i):
        if i==144:
            return 144
        a,b,c,d = G[i]
        return id_of[-b%4,(a-b)%4,c,(d+c)%3]
    need(all(psi(psi(psi(i)))==i for i in range(145)) and psi(9)!=9, 'order 3')
    seed = [[144,1,2]+data['fix_inf_elems']]+data['fixed_blocks']
    need(all(set(map(psi,b))==set(b) for b in seed), 'fixed blocks')
    for b in data['moving_blocks']:
        for _ in range(3):
            seed.append(b)
            b = list(map(psi,b))
    need(all(type(x) is int for b in seed for x in b) and
         sorted(sum(seed,[]))==list(range(1,145)), 'starter partition')
    U = {id_of[a,b,0,d] for a in (0,2) for b in (0,2) for d in range(3)}
    delta = Counter(op(i,j,-1) for b in seed for i,j in permutations(b,2) if max(i,j)<144)
    need(delta=={i:10 if i in U else 11 for i in range(1,144)}, 'starter differences')
    print('starter 145: 11 differences x10, 132 x11, infinity degree 11')
    rows = [[[op(i,j) for i in b] for b in seed] for j in range(144)]
    cosets = {}
    for i in range(144):
        cosets.setdefault(min(op(u,i) for u in U),[]).append(i)
    need(len(cosets)==12, 'cosets')
    rows.append(list(cosets.values()))
    return rows

def controls(rows):
    import copy
    need(scan(13,[[sorted(set(range(13))-{x})] for x in range(13)],True)=={1:13}, 'known')
    for what in ('label','out','plays twice','bye repeated','byes','pair','block size','round size'):
        t = copy.deepcopy(rows)
        b,c = t[0][:2]
        if what=='label': c[c.index(1)] = True
        if what=='out': b[0] = 85
        if what=='plays twice': b[0] = c[0]
        if what=='bye repeated': t[0] = t[1]
        if what=='byes': t.pop()
        if what=='pair': b[0],c[0] = c[0],b[0]
        if what=='block size': b.pop()
        if what=='round size': t[0].pop()
        try:
            scan(85,t)
        except ValueError as e:
            need(str(e).startswith('label' if what=='out' else what), 'wrong failure '+str(e))
        else:
            raise RuntimeError('accepted '+what)
    print('positive and 8 negative controls passed')

def report(v, rds, repeats=0):
    need((v-1)//12 in PRINTED,'not in Table 6')
    hist = scan(v,rds,simple=not repeats)
    total = v*(v-1)//12
    expected = {1:total-11*repeats}
    if repeats:
        expected[11]=repeats
    need(hist==expected, 'unexpected block histogram')
    print(f'v={v}, byes={v}x1, pairs={v*(v-1)//2}x11, blocks={sum(hist.values())}/{total}, histogram={hist}',flush=True)

def product13(B):
    for bye,rd in enumerate(B):
        for slope in range(13):
            out = [[13*bye+j for j in range(13) if j!=slope]]
            for b in rd:
                for intercept in range(13):
                    out.append([13*x+(i*slope+intercept)%13 for i,x in enumerate(b)])
            yield out

def frame(q):
    # Return holey classes indexed by the point (hole*12 + class).
    R = [[] for _ in range(12*q)]
    if q == 14:
        # affine incidence by normal vector, normalizing the nonzero RHS to 1
        points = [(r,r*s%13) for s in range(13) for r in range(1,13)]
        points += [(0,r) for r in range(1,13)]
        for a,b in points:
            L = [i for i,(x,y) in enumerate(points) if (a*x+b*y)%13==1]
            for p in L:
                R[p].append([x for x in L if x!=p])
    else:
        need(q in (13,17),'field')
        # Paley complementary sixes, then the full set.
        for center in range(q):
            for c in range(11):
                A = {11} | {(c+i*i)%11 for i in range(1,6)}
                for side in (A,set(range(12))-A):
                    for t in range(1,(q+1)//2):
                        R[12*center+c].append([12*((center+sgn*t*j)%q)+x
                            for j,x in enumerate(sorted(side),1) for sgn in (1,-1)])
            for t in range(1,q):
                R[12*center+11].append([12*((center+t*j)%q)+x
                    for x,j in enumerate(k for r in range(1,7) for k in (r,-r))])
    # Add common infinity for testing every constituent, even when used unfilled.
    F = [rd + [[j for j in range(12*(i//12),12*(i//12)+12) if j!=i]+[12*q]]
         for i,rd in enumerate(R)]
    F.append([list(range(j,j+12)) for j in range(0,12*q,12)])
    scan(12*q+1,F,True)
    return R,F

def field(q):
    if q == 25:
        def add(x,y):
            return (x+y)%5+5*((x//5+y//5)%5)
        def mul(x,y):
            b,a = divmod(x,5)
            d,c = divmod(y,5)
            return (a*c+2*b*d)%5+5*((a*d+b*c)%5)
        return add,mul
    if q == 121:
        def add(x,y):
            return (x+y)%11+11*((x//11+y//11)%11)
        def mul(x,y):
            a,b = divmod(x,11)
            c,d = divmod(y,11)
            return (b*d-a*c)%11+11*((a*d+b*c)%11)
    elif q == 49:
        def add(x,y):
            return (x+y)%7+7*((x//7+y//7)%7)
        def mul(x,y):
            a,b = divmod(x,7)
            c,d = divmod(y,7)
            return (b*d-a*c)%7+7*((a*d+b*c)%7)
    elif q == 27:
        # F_3[x] / (x^3 + 2x + 1), c0 + 3*c1 + 9*c2, x^3 = 2 + x, x^4 = 2x + x^2
        def add(x,y):
            return ((x%3+y%3)%3 + 3*(((x//3)%3+(y//3)%3)%3)
                    + 9*((x//9+y//9)%3))
        def mul(x,y):
            a0,a1,a2 = x%3,(x//3)%3,x//9
            b0,b1,b2 = y%3,(y//3)%3,y//9
            p0 = a0*b0
            p1 = a0*b1 + a1*b0
            p2 = a0*b2 + a1*b1 + a2*b0
            p3 = a1*b2 + a2*b1
            p4 = a2*b2
            return (p0+2*p3)%3 + 3*((p1+p3+2*p4)%3) + 9*((p2+p4)%3)
    elif q == 9:
        # F_3[X] / (X^2 + 1), c0 + 3*c1
        def add(x,y):
            return (x+y)%3+3*((x//3+y//3)%3)
        def mul(x,y):
            a,b = divmod(x,3)
            c,d = divmod(y,3)
            return (b*d-a*c)%3+3*((a*d+b*c)%3)
    elif q == 8:
        # F_2[X] / (X^3 + X + 1), bit i is the coefficient of X^i
        def add(x,y):
            return x^y
        def mul(x,y):
            z = 0
            while y:
                if y&1:
                    z ^= x
                x = (x<<1) ^ (11 if x>=4 else 0)
                y >>= 1
            return z
    elif q==16:
        def add(x,y):
            return x^y
        def mul(x,y):
            z = 0
            while y:
                if y&1:
                    z ^= x
                x = (x<<1) ^ (19 if x>=8 else 0)
                y >>= 1
            return z
    else:
        def add(x,y):
            return (x+y)%q
        def mul(x,y):
            return x*y%q
    return add,mul

def cyclo(q):
    add,mul = field(q)
    def twelfth(a):
        x=1
        for _ in range(12):
            x=mul(x,a)
        return x==1
    H = [a for a in range(1,q) if twelfth(a)]
    need(len(H)==12,'roots')
    todo = set(range(1,q))
    starter = []
    while todo:
        a = min(todo)
        b = sorted(mul(a,x) for x in H)
        starter.append(b)
        todo.difference_update(b)
    inv = [next(y for y in range(q) if add(x,y)==0) for x in range(q)]
    diff = Counter(add(x,inv[y]) for b in starter for x,y in permutations(b,2))
    need(diff=={d:11 for d in range(1,q)},'cyclotomic differences')
    return starter

def trunc(m,B,w=7):
    # Last column is slope itself. Each inflated point collects its own partial
    # classes from all incident lines, then one round of its group's filling.
    A = {q:frame(q)[0] for q in (13,14)}
    add,mul=field(m)
    N = (13*m+w)*12
    rows = [[] for _ in range(N+1)]
    for s,t in product(range(m),repeat=2):
        line = [m*i+add(t,mul(s,i)) for i in range(13)]
        if s<w:
            line.append(13*m+s)
        label = [12*x+i for x in line for i in range(12)]
        for p,rd in zip(label,A[len(line)],strict=True):
            rows[p].extend([[label[x] for x in b] for b in rd])
    if m==16:
        st = cyclo(193)
        big = [[[(x+y)%193 for x in b] for b in st] for y in range(193)]
        scan(193,big,True)
    else:
        big = frame(m)[1]
    for col,filling in enumerate([big]*13+[B]):
        label = list(range(col*m*12,col*m*12+len(filling)-1))+[N]
        for p,rd in zip(label,filling,strict=True):
            rows[p].extend([[label[x] for x in b] for b in rd])
    return rows

def extend(q,B,D=None):
    # Yin and Miao: T has one point per symbol of the small NRB.
    # D is a starter of an NRB on q points: the cosets of the twelfth roots in
    # the field of order q, or a given starter over the integers modulo q when
    # 2, ..., 11 are invertible there.
    add,mul=field(q)
    if D is None:
        D = cyclo(q)
    else:
        need(q not in (16,27,49,121) and all(q%p for p in (2,3,5,7,11)),'ring')
    w = len(B)
    cut = (w-1)//12
    T = [0]+sum(D[:cut],[])
    need(len(T)==w and w<=q,'small NRB')
    tail = sum(D[cut:],[])
    def line(g,t):
        return [i*q+add(g,mul(i+1,t)) for i in range(12)]
    for t in range(q):
        projections = [line(g,t) for g in T]
        copies = [line(g,t) for g in tail]
        for i in range(12):
            out = [b[:i]+b[i+1:]+[12*q+f] for f,b in enumerate(projections)]
            if i!=0:
                out.extend(copies)
            else:
                for b in D[cut:]:
                    out.extend([[j*q+add(x,mul(j+1,t)) for x in b] for j in range(12)])
            for b in D[:cut]:
                out.append([i*q+add(x,mul(i+1,t)) for x in b])
            yield out
    for g,rd in zip(T,B,strict=True):
        yield [line(g,t) for t in range(q)] + [[12*q+i for i in b] for b in rd]

CYCLIC = {133: (46,
       [(3, [38, 95, 40, 131, 50, 64, 100, 128, 110, 61, 109, 81]),
        (2, [69, 103, 94, 29, 51, 53, 101, 118, 47, 37, 88, 8]),
        (6, [23, 5, 125, 121, 116, 89, 32, 77, 20, 21, 105, 90])]),
 217: (9,
       [(3, [31, 93, 45, 38, 143, 87, 59, 15, 85, 120, 29, 92]),
        (15, [161, 52, 24, 126, 118, 16, 193, 123, 148, 32, 83, 138])]),
 493: (162,
       [(1, [30, 86, 104, 128, 136, 153, 331, 340, 357, 378, 423, 492]),
        (2, [34, 174, 203, 204, 270, 281, 289, 290, 319, 444, 459, 484]),
        (2, [50, 51, 68, 137, 221, 238, 255, 272, 327, 425, 442, 472]),
        (4, [20, 52, 78, 89, 132, 194, 234, 252, 402, 431, 458, 480]),
        (8, [13, 112, 178, 226, 258, 259, 300, 371, 383, 389, 422, 456]),
        (8, [14, 108, 207, 321, 341, 346, 351, 400, 403, 416, 418, 430]),
        (8, [67, 113, 129, 138, 219, 261, 264, 277, 280, 436, 437, 478]),
        (8, [56, 99, 106, 200, 220, 243, 339, 353, 376, 420, 451, 452])]),
 505: (32,
       [(2, [64, 81, 114, 124, 202, 221, 284, 303, 381, 391, 424, 441]),
        (10, [7, 24, 116, 142, 151, 204, 301, 354, 363, 389, 481, 498]),
        (10, [65, 77, 102, 128, 178, 200, 305, 327, 377, 403, 428, 440]),
        (10, [39, 40, 52, 104, 138, 249, 256, 367, 401, 453, 465, 466]),
        (10, [5, 35, 48, 103, 171, 216, 289, 334, 402, 457, 470, 500])]),
 817: (724,
       [(3, [57, 109, 133, 195, 247, 304, 453, 496, 570, 625, 627, 668]),
        (1, [19, 38, 114, 228, 380, 399, 475, 551, 608, 646, 684, 760]),
        (1, [76, 171, 209, 266, 285, 361, 437, 456, 532, 589, 741, 779]),
        (18, [123, 144, 154, 176, 211, 241, 321, 354, 379, 517, 597, 761]),
        (18, [18, 73, 216, 284, 297, 404, 528, 559, 618, 725, 788, 807]),
        (18, [63, 170, 220, 279, 389, 534, 544, 568, 624, 637, 711, 780]),
        (9, [127, 255, 308, 432, 518, 520, 548, 557, 563, 566, 763, 771])]),
 1057: (226,
        [(3, [18, 95, 144, 151, 158, 207, 284, 564, 599, 760, 795, 906]),
         (30, [56, 177, 345, 471, 504, 598, 671, 693, 722, 997, 1028, 1034]),
         (15, [5, 44, 48, 107, 227, 405, 455, 528, 602, 694, 901, 967]),
         (15, [163, 260, 344, 387, 396, 720, 790, 821, 871, 941, 963, 1045]),
         (15, [109, 139, 193, 212, 246, 314, 343, 358, 369, 537, 714, 996]),
         (10, [111, 135, 223, 341, 451, 493, 670, 981, 985, 993, 998, 1018])])}

def cyclic_starter(v):
    g,rows=CYCLIC[v]
    start=[]
    for length,b in rows:
        orbit=[sorted(pow(g,i,v)*x%v for x in b) for i in range(length+1)]
        need(orbit[0]==orbit[-1] and orbit[0] not in orbit[1:-1],'period')
        start.extend(orbit[:-1])
    need(sorted(sum(start,[]))==list(range(1,v)),'cyclic partition')
    d=Counter((x-y)%v for b in start for x,y in permutations(b,2))
    need(d=={x:11 for x in range(1,v)},'cyclic differences')
    norm={tuple(sorted((x-y)%v for x in b)) for b in start for y in b}
    need(len(norm)==v-1,'translation collision')
    return start

def cyclic(v):
    start=cyclic_starter(v)
    for t in range(v):
        yield [[(x+t)%v for x in b] for b in start]

def ring493():
    # 493 = 17 x 29 is not a prime power, but 2, ..., 11 are invertible modulo
    # 493, which is all the extension needs. The cyclic design on 493 points
    # takes the place of the field cosets; the small design is the one on the
    # field of order 349. Both are checked here before they are used.
    start=cyclic_starter(493)
    need(scan(493,cyclic(493),True)=={1:20213},'ingredient 493')
    small=[[[(x+y)%349 for x in b] for b in cyclo(349)] for y in range(349)]
    need(scan(349,small,True)=={1:10121},'ingredient 349')
    print('ingredients: cyclic 493 and field 349, both simple, pairs x11')
    return extend(493,small,start)

MIXED = ('00032032221','02321203102','02212332001')

def mixed36(q):
    # Frame with q holes of size 36 from 36 classes on 36 labels, then one extra point.
    # Label 12i+x is (i,x) with i modulo 3 and x modulo 11, or x = 11 for the star.
    need(q in (19,29,89),'field')
    classes = [[list(range(12*i,12*i+12)) for i in range(3)] for _ in range(3)]
    for z in range(3):
        for t in range(11):
            b = [[12*((1+z)%3)+11,12*((2+z)%3)+11],[12*z+11],[],[]]
            for i,row in enumerate(MIXED):
                for x,c in enumerate(row):
                    b[int(c)].append(12*((i+z)%3)+(x+t)%11)
            classes.append(b)
    weight = Counter()
    for cl in classes:
        need(sorted(sum(cl,[]))==list(range(36)),'class')
        for b in cl:
            need(len(b) in (6,12),'class block')
            for x in b:
                weight[x,x] += 12//len(b)-1       # sixes through x
            for x,y in combinations(sorted(b),2):
                weight[x,y] += 12//len(b)         # one per twelve, two per six
    need(len(weight)==666 and set(weight.values())=={11},'weighted label pairs')
    partial = []
    delta = Counter()
    for j,cl in enumerate(classes):
        rd = []
        for b in cl:
            if len(b)==6:
                for t in range(1,(q+1)//2):
                    rd.append([(a,sgn*k*t%q) for k,a in enumerate(b,1) for sgn in (1,-1)])
            else:
                coef = list(range(1,13))
                if j<3:
                    coef[0],coef[j] = coef[j],coef[0]
                for t in range(1,q):
                    rd.append([(a,k*t%q) for a,k in zip(b,coef,strict=True)])
        need(sorted(sum(rd,[]))==[(a,y) for a in range(36) for y in range(1,q)],'partial class')
        for b in rd:
            for (a,y1),(e,y2) in permutations(b,2):
                delta[a,e,(y2-y1)%q] += 1
        partial.append(rd)
    need(len(delta)==36*36*(q-1) and all(k[2] and n==11 for k,n in delta.items()),'frame differences')
    fill = cyclo(37)
    last = []
    for y in range(q):
        local = [36*y+a for a in range(36)]+[36*q]
        for j,rd in enumerate(partial):
            yield ([[36*((z+y)%q)+a for a,z in b] for b in rd] +
                   [[local[(x+j)%37] for x in b] for b in fill])
        last.extend([[local[(x+36)%37] for x in b] for b in fill])
    yield last

HALF_ORBIT = {
    1141: ((2,2,3,5), 19, 2,
           lambda c: (c[1], c[0], (-c[2])%3, c[3]),
           [[153,996,90,124,335,34], [378,1,294,976,502,166],
            [539,112,139,1016,288,562], [453,559,485,984,952,71],
            [369,135,529,317,347,900], [486,431,935,183,877,416]],
           [[1125,1119,848,1135,866,500,324,450,599,274,919,1004],
            [961,344,772,812,776,780,53,195,712,464,120,550]]),
    3241: ((8,3,5), 27, 3,
           lambda c: ((3*c[0])%8, c[1], c[2]),
           [[2202,860,489,1193,903,1061], [1687,614,2277,563,736,1032],
            [2297,721,336,499,690,764], [2105,2372,1666,2329,2235,411]],
           [[2251,1794,1825,3038,910,2832,711,1884,2348,2452,1282,1733],
            [1951,1283,1994,589,75,2935,1838,221,2681,1448,983,381],
            [1896,1264,166,3022,3093,1012,2801,2170,1114,932,1610,28],
            [2906,1474,846,2486,2989,2504,2968,2707,136,685,1921,1482],
            [770,3123,1761,1325,119,3070,90,196,2454,2838,2654,2548],
            [293,1447,2884,2766,3220,537,2617,1548,2704,1162,2881,426],
            [584,2004,952,354,1629,1716,2411,596,3197,1260,1121,949],
            [7,1354,2777,2142,2049,2635,2132,3203,3173,801,246,317]]),
    6289: ((4,4,3), 131, 2,
           lambda c: ((-c[1])%4, (-c[0])%4, c[2]),
           [[445,1275,3577,3882,2326,788], [2381,2055,2549,2039,2948,3100],
            [2114,1483,3776,1095,4321,2788], [5235,2664,998,2713,59,4158]],
           [[2407,5820,4481,3638,3234,2331,496,4939,3456,722,3328,1334],
            [184,4048,5408,1454,313,3738,5251,1614,768,1825,6156,4909]]),
}

def half_orbit_frame(v):
    dims, q, z, beta_fn, half_sets, full_blocks = HALF_ORBIT[v]
    H = list(product(*(range(d) for d in dims)))
    h = len(H)
    need(h * q + 1 == v, 'order')
    id_of = {c: i for i, c in enumerate(H)}
    add_h = [[id_of[tuple((a+b)%d for a,b,d in zip(H[i],H[j],dims))] for j in range(h)] for i in range(h)]
    sub_h = [[id_of[tuple((a-b)%d for a,b,d in zip(H[i],H[j],dims))] for j in range(h)] for i in range(h)]
    beta = [id_of[beta_fn(c)] for c in H]
    need(all(beta[beta[i]] == i for i in range(h)), 'beta involution')
    add_f, mul_f = field(q)
    neg_f = [next(w for w in range(q) if add_f(y, w) == 0) for y in range(q)]
    sub_f = [[add_f(y1, neg_f[y2]) for y2 in range(q)] for y1 in range(q)]
    pows = [1]
    for _ in range(q - 2):
        pows.append(mul_f(pows[-1], z))
    need(len(set(pows)) == q - 1 and mul_f(pows[-1], z) == 1, 'primitive')
    half_ord = (q - 1) // 2
    need(half_ord % 2 == 1 and pows[half_ord] == neg_f[1], 'half order')
    def psi(p):
        a, y = divmod(p, q)
        return beta[a] * q + mul_f(z, y)
    def tau(p):
        a, y = divmod(p, q)
        return beta[a] * q + neg_f[y]
    c0 = []
    for hs in half_sets:
        blk = list(hs) + [tau(p) for p in hs]
        need(len(set(blk)) == 12, 'half block')
        cur = blk
        for _ in range(half_ord):
            c0.append(cur)
            cur = [psi(p) for p in cur]
        need(set(cur) == set(blk), 'half period')
    for fb in full_blocks:
        cur = list(fb)
        for _ in range(q - 1):
            c0.append(cur)
            cur = [psi(p) for p in cur]
        need(set(cur) == set(fb), 'full period')
    need(sorted(sum(c0, [])) == [a*q+y for a in range(h) for y in range(1, q)], 'frame partition')
    diff = Counter()
    for blk in c0:
        for p1, p2 in permutations(blk, 2):
            a1, y1 = divmod(p1, q)
            a2, y2 = divmod(p2, q)
            diff[sub_h[a1][a2], sub_f[y1][y2]] += 1
    need(len(diff) == h * (q - 1) and all(k[1] and n == 11 for k, n in diff.items()), 'frame differences')
    c0_dec = [[divmod(p, q) for p in blk] for blk in c0]
    add_fill, _ = field(h + 1)
    fill = cyclo(h + 1)
    inf = h * q
    last = []
    for y in range(q):
        local = [inf] + [a*q + y for a in range(h)]
        fill_y = [[[local[add_fill(x, e)] for x in b] for b in fill] for e in range(h + 1)]
        last.extend(fill_y[0])
        for a in range(h):
            ash = [add_h[u][a] * q for u in range(h)]
            ysh = [add_f(u, y) for u in range(q)]
            yield [[ash[u] + ysh[w] for u, w in blk] for blk in c0_dec] + fill_y[a + 1]
    yield last

SEEDS20 = (
    ((1,5,5),(0,7,17),(1,3,15),(3,6,14),(3,7,13),(2,3,6),(1,3,18),(0,0,7),(1,1,1),(1,5,11),(0,1,10)),
    ((1,0,6),(2,7,5),(0,2,15),(1,6,16),(0,7,18),(3,8,11),(3,1,10),(0,1,14),(3,8,2),(2,0,12),(0,6,4)),
    ((3,8,16),(1,3,2),(2,2,1),(0,2,14),(2,2,10),(0,7,11),(0,3,12),(1,4,4),(0,2,5),(2,1,6),(3,7,9)),
    ((0,0,4),(2,3,10),(3,7,2),(3,7,8),(1,6,15),(0,6,3),(1,4,12),(3,3,6),(3,4,18),(2,8,13),(0,7,14)),
    ((2,1,7),(2,6,10),(1,8,4),(2,5,5),(1,1,17),(0,2,9),(3,6,6),(0,1,11),(1,3,8),(1,8,18),(3,1,1),(3,0,16)),
    ((3,3,13),(1,0,18),(2,2,3),(3,4,2),(2,6,15),(3,5,4),(3,7,6),(2,6,12),(0,6,11),(0,4,14),(1,2,16),(1,1,8)),
    ((2,0,2),(2,5,4),(2,3,16),(2,0,1)),
    ((0,4,16),(1,4,6),(2,2,14),(3,4,18)),
)
LAYERS20 = ('0111110100000011101100010010100010000011011100001001111101100110000100110000',
            '0111111001001000001111011010110100011010101001111101101101100111101101110111')

def affine20(n):
    # Frame with nineteen holes y and one further hole I, all of size 36n, then
    # one extra point. n = 1 gives 721 points. n = 2 gives 1441: two layers, with
    # a colour bit on every point.
    need(n in (1,2),'layers')
    v = 720*n+1
    def image(p,e):
        a,b,y = p
        return a,(b+e)%9,y*pow(4,e,19)%19
    P,Q = [],[]
    index = 0
    for j,row in enumerate(SEEDS20):
        pts = list(enumerate(row,index))
        index += len(row)
        if j<6:
            P.extend((j if j<4 else None,e,[(i,image(p,e)) for i,p in pts]) for e in range(9))
        else:
            (P if j==6 else Q).extend(
                (None,e,[(i,image(p,e+3*k)) for k in range(3) for i,p in pts]) for e in range(3))
    need(index==76 and len(P)==57 and len(Q)==3,'seed shape')
    bits = LAYERS20 if n==2 else ('0'*76,)
    def lab(a,b,y,z):
        return n*(36*y+9*a+b)+z
    rounds = [None]*(v-1)+[[]]
    delta = Counter()
    near = Counter()
    for h in range(n):
        Ph,Qh = [],[]
        for w in range(n):
            for j,e,pts in P:
                extra = None
                if j is not None:
                    r,c = (j,w) if h==0 else ((2,0,1,3)[j],w^int(j==3))
                    extra = 684*n+n*(9*r+e)+c
                Ph.append(([(a,b,y,int(bits[h][i])^w) for i,(a,b,y) in pts],extra))
            for j,e,pts in Q:
                Qh.append(([(a,b,y,int(bits[h][i])^w) for i,(a,b,y) in pts],None))
        need(sorted(p for b,_ in Ph for p in b)==[(a,b,y,z) for a in range(4) for b in range(9)
             for y in range(1,19) for z in range(n)],'P partition')
        need(sorted(x for _,x in Ph if x is not None)==list(range(684*n,720*n)),'I points')
        need(sorted((a,b,z) for blk,_ in Qh for a,b,y,z in blk)==
             [(a,b,z) for a in range(4) for b in range(9) for z in range(n)],'Q projection')
        for blk,x in Ph+Qh:
            need(len(blk)==(12 if x is None else 11),'seed block')
            for (a,b,y,z),(c,e,u,t) in permutations(blk,2):
                delta[(a-c)%4,(b-e)%9,(y-u)%19,z,t] += 1
            if x is not None:
                for p in blk:
                    near[x,p[3]] += 1
        for a,b,y in product(range(4),range(9),range(19)):
            rounds[lab(a,b,y,h)] = [[lab((a+c)%4,(b+e)%9,(y+u)%19,z) for c,e,u,z in blk]
                                    +([] if x is None else [x]) for blk,x in Ph]
        for a,b in product(range(4),range(9)):
            rounds[684*n+n*(9*a+b)+h] = [[lab((a+c)%4,(b+e)%9,(y+u)%19,z) for c,e,u,z in blk]
                                         for y in range(19) for blk,_ in Qh]
    need(len(delta)==648*n*n and all(k[2] and c==11 for k,c in delta.items()),'frame differences')
    need(len(near)==36*n*n and set(near.values())=={11},'neighbours in I')
    fill = cyclo(36*n+1)
    for hole in range(20):
        local = list(range(36*n*hole,36*n*(hole+1)))+[v-1]
        for s,p in enumerate(local):
            rounds[p].extend([[local[(x+s)%(36*n+1)] for x in b] for b in fill])
    return rounds

NINE = ((4,5,7,8,1),(6,7,9,10,3),(1,5,8,9,0),(0,3,7,10,2),(1,2,5,9,4),(1,6,7,9,5))

def colours(v):
    # Frame with q holes of size 12n from twelve labels and n colours, then one
    # extra point. A position of a block carries a slope and an offset, and
    # starter number n*s+u gives it the colour slope*u+offset.
    q,n = {1633:(17,8),1717:(13,11),1837:(17,9)}[v]
    h = 12*n
    add,mul = field(n)
    neg = [next(y for y in range(n) if add(x,y)==0) for x in range(n)]
    T = (1,2,3,5,6,9) if n==11 else tuple(range(1,9))
    need(sorted(min(t,q-t) for t in T)==list(range(1,(q+1)//2)),'half system')
    splits = []
    for s in range(11):
        A = {11} | {(s+i*i)%11 for i in range(1,6)}
        splits.append((sorted(A),sorted(set(range(12))-A)))
    def together(x,y):
        J = [s for s in range(11) if (x in splits[s][0])==(y in splits[s][0])]
        need(len(J)==5,'shared sides')
        return J,[s for s in range(11) if s not in J]
    def coefficients(side):
        if n==8:
            return dict(zip(side,range(1,7)))
        if n==11:
            rest = [2,3,4,5]+[1]*(11 not in side)+[6]*(0 not in side)
            c = dict(zip([a for a in side if a not in (0,11)],rest,strict=True))
            if 11 in side:
                c[11] = 1
            if 0 in side:
                c[0] = 7
            return c
        c = {}
        pairs = [(1,2),(3,6),(4,8),(5,10)]
        for j in range(6):
            if 2*j in side and 2*j+1 in side:
                c[2*j],c[2*j+1] = pairs.pop(0)
        free = [k for k in range(1,9) if k not in c.values() and 17-k not in c.values()]
        for a in side:
            if a not in c:
                c[a] = free.pop(0)
        return c
    def rule(s,a,sgn,y):
        # slope key and offset of label a at hole y = (-1)^sgn c_a t in split s
        j,p = divmod(a,2)
        if n==11:
            if a in (0,11):
                J,K = together(0,11)
                m = (1,3,4,5,9)[J.index(s)] if s in J else -(0,1,3,4,5,9)[K.index(s)]
                return 0,(1-2*sgn)*m*(1 if a==11 else 2)%11
            return a,(s if y in T else -s)%11
        J,K = together(2*j,2*j+1)
        if n==8:
            if s not in J:
                return (j,0),sgn*(0,2,3,5,6,7)[K.index(s)]
            r = J.index(s)
            if r<2:
                return (j,0),(p*(0,2)[r])^(sgn*(1,4)[r])
            return (j,sgn),p*(3,5,7)[r-2]
        need(sorted(NINE[j])==J,'listed splits')
        r = NINE[j].index(s) if s in J else 5+(K.index(s)+j)%6
        if r in (4,10):
            return (a,sgn),0
        C = (1,2,3,6,None,0,4,5,7,8)[r]
        if p:
            C = mul(C,4)
        return (2*j,0),(C if y*pow(2**p,-1,17)%17 in T else neg[C])
    starters = []
    for s in range(12):
        blocks = []
        if s<11:
            for side in splits[s]:
                c = coefficients(side)
                need(len({min(k,q-k) for k in c.values()})==6,'coefficients')
                for t in T:
                    blocks.append([(a,y)+rule(s,a,sgn,y) for a in side for sgn in (0,1)
                                   for y in [(1-2*sgn)*c[a]*t%q]])
        else:
            for t in range(1,q):
                blocks.append([(a,(a+1)*t%q,a%11 if n==11 else a//2,4*(a%2) if n==8 else 0)
                               for a in range(12)])
        for u in range(n):
            out = []
            for b in blocks:
                keys = sorted({k for _,_,k,_ in b})
                need(len(keys)<=n,'slopes')
                slope = {k:(k if n==11 or s==11 else i) for i,k in enumerate(keys)}
                out.append([(a,y,add(mul(slope[k],u),off)) for a,y,k,off in b])
            starters.append(out)
    delta = Counter()
    for st in starters:
        need(sorted((a,y) for b in st for a,y,_ in b)==
             [(a,y) for a in range(12) for y in range(1,q)],'starter cover')
        for b in st:
            for (a,y,z),(c,u,w) in permutations(b,2):
                delta[a,c,(y-u)%q,add(z,neg[w])] += 1
    need(len(delta)==144*(q-1)*n and all(k[2] and c==11 for k,c in delta.items()),'frame differences')
    rounds = [[[h*((y+p//h)%q)+n*a+add(z,c) for a,y,z in b] for b in starters[p%h] for c in range(n)]
              for p in range(v-1)]
    rounds.append([])
    fill = cyclic_starter(133) if h==132 else cyclo(h+1)
    for hole in range(q):
        local = list(range(h*hole,h*hole+h))+[v-1]
        for s,p in enumerate(local):
            rounds[p].extend([[local[(x+s)%(h+1)] for x in b] for b in fill])
    return rounds

SEEDS253 = (
    '2020 0223 2202 0114 0225 1026 1116 3110 3104 1106 3201 0224',
    '2102 0010 1206 3003 1212 1024 1120 1216 0015 2014 3113 3225',
    '3023 0213 3116 3021 1025 1112 0104 0020 3115 2122 1226 0201',
    '2123 3111 2226 3224 1204 0214 1005 1121 0003 1001 3002 1213',
    '2206 2214 2115 2223 2110 2013 2005 0024 1101 3203 1222 3020',
    '0205 2121 2211 0001 2222 3126 2106 3012 3214 0215 1110 3103',
    '0124 2216 1211 0105',
    '2004 3024 0111 0125',
)

SEEDS265 = (
    '1002 0105 1213 3122 2111 3015 0110 3123 3124 0001 2026',
    '3120 3004 2012 3224 1202 1125 3213 3215 1101 2221 3014',
    '0204 3023 1206 2022 2110 3102 0220 2113 3201 0211 0124',
    '1112 1111 0122 1006 2003 0102 0014 1024 1013 0223 2105',
    '0015 2016 3105 1113 1124 2120 2102 2025 0123 3006 3114 0226',
    '3206 0121 0003 2112 0013 1114 0115 3010 3011 2205 2202 2125',
    '1110 1022 1220 0206 3223 2215 1026 0214 1025 1105 2001 2021',
    '0111 3013 1021 2123',
)

def shear_frame(v):
    # Frames of type 12^21 (v=253, XOR on a) and 12^22 (v=265, mod 4 on a)
    # via the order-3 shear A(a,b,z,r) = (a, (b+z)%3, z, 2r%7), then one extra point.
    need(v in (253,265),'shear order')
    extra = (v == 265)
    raw = SEEDS265 if extra else SEEDS253
    rows = [[tuple(map(int,w)) for w in line.split()] for line in raw]
    def lab(p):
        a,b,z,r = p
        return 12*(7*z+r)+3*a+b
    def img(p,j):
        a,b,z,r = p
        return a,(b+j*z)%3,z,r*pow(2,j,7)%7
    def add_a(x,y):
        return (x+y)%4 if extra else (x^y)
    def sub_a(x,y):
        return (x-y)%4 if extra else (x^y)
    P,Q = [],[]
    if not extra:
        for row in rows[:6]:
            for j in range(3):
                P.append(([img(p,j) for p in row],None))
        for row in rows[6:]:
            P.append(([img(p,j) for j in range(3) for p in row],None))
    else:
        for i,row in enumerate(rows[:4]):
            for j in range(3):
                P.append(([img(p,j) for p in row],252+3*i+j))
        for row in rows[4:7]:
            for j in range(3):
                P.append(([img(p,j) for p in row],None))
        Q.append(([img(p,j) for j in range(3) for p in rows[7]],None))
    need(sorted([lab(p) for blk,_ in P for p in blk]+[x for _,x in P if x is not None])==list(range(12,v-1)),'P partition')
    if extra:
        need(sorted((a,b) for blk,_ in Q for a,b,_,_ in blk)==[(a,b) for a in range(4) for b in range(3)],'Q projection')
    delta = Counter()
    for blk,_ in P+Q:
        for (a,b,z,r),(c,e,u,w) in permutations(blk,2):
            delta[lab((sub_a(a,c),(b-e)%3,(z-u)%3,(r-w)%7))] += 1
    need(len(delta)==240 and all(12<=k<252 and n==11 for k,n in delta.items()),'frame differences')
    rounds = [None]*v
    for z in range(3):
        for r in range(7):
            hole = [12*(7*z+r)+3*a+b for a in range(4) for b in range(3)]
            for a in range(4):
                for b in range(3):
                    p = 12*(7*z+r)+3*a+b
                    rd = [[lab((add_a(c,a),(e+b)%3,(u+z)%3,(w+r)%7)) for c,e,u,w in blk]+([] if x is None else [x]) for blk,x in P]
                    rd.append([v-1]+[q for q in hole if q!=p])
                    rounds[p] = rd
    if extra:
        inf_hole = list(range(252,264))
        qblk = Q[0][0]
        for a in range(4):
            for b in range(3):
                p = 252+3*a+b
                rd = [[lab((add_a(c,a),(e+b)%3,(u+z)%3,(w+r)%7)) for c,e,u,w in qblk] for z in range(3) for r in range(7)]
                rd.append([v-1]+[q for q in inf_hole if q!=p])
                rounds[p] = rd
    rounds[v-1] = [[12*(7*z+r)+3*a+b for a in range(4) for b in range(3)] for z in range(3) for r in range(7)]+([list(range(252,264))] if extra else [])
    return rounds

SEEDS385 = (
    # Four rows of 11 (receive I(i,j) = 372+3i+j under T^j)
    ((3,1,25),(0,2,15),(1,2,14),(0,2,9),(3,1,28),(0,2,16),(1,0,1),(2,2,4),(1,0,23),(0,2,20),(1,0,22)),
    ((2,2,3),(2,0,21),(2,2,9),(0,1,15),(0,0,12),(1,1,11),(0,0,2),(0,0,19),(2,0,8),(3,1,29),(3,1,27)),
    ((3,0,17),(2,1,26),(3,0,21),(0,0,30),(1,0,9),(2,2,8),(2,1,3),(3,0,20),(1,2,2),(2,0,5),(1,1,4)),
    ((0,1,25),(0,2,12),(2,1,16),(0,1,14),(1,1,18),(3,0,4),(0,0,8),(0,0,1),(3,1,13),(0,2,27),(2,1,11)),
    # Six rows of 12 (pure finite blocks under T^j)
    ((3,0,10),(0,1,19),(3,1,6),(2,2,23),(3,1,22),(3,2,25),(1,0,24),(2,0,26),(2,0,12),(2,2,17),(1,2,29),(2,0,1)),
    ((2,0,3),(0,2,22),(3,2,5),(1,1,16),(1,2,15),(2,2,11),(2,1,10),(0,1,20),(0,1,17),(1,1,30),(1,1,26),(1,1,7)),
    ((3,2,19),(2,0,18),(2,0,16),(0,0,23),(2,2,27),(3,1,24),(0,2,26),(0,1,6),(2,0,7),(0,0,20),(3,0,29),(3,2,28)),
    ((1,1,23),(3,1,14),(3,0,13),(1,2,9),(3,0,8),(1,2,19),(0,0,16),(1,0,5),(2,2,26),(2,1,1),(3,2,10),(3,2,6)),
    ((3,2,13),(3,1,4),(1,1,21),(1,2,10),(2,1,2),(2,1,20),(1,2,5),(1,2,7),(0,2,11),(3,1,16),(0,2,24),(0,0,25)),
    ((0,2,29),(3,2,24),(1,0,11),(1,1,13),(2,0,17),(3,2,26),(1,2,21),(3,1,8),(0,0,28),(0,0,15),(3,0,22),(1,0,3)),
    # Two rows of 4: T-fixed finite block in P, and T-fixed block Q
    ((2,2,2),(1,2,16),(2,0,29),(1,2,30)),
    ((0,0,8),(1,0,22),(2,0,16),(3,0,1)),
)

def affine32():
    # Frame of type 12^32 over (Z2^2 x Z3) x Z31 plus one fixed hole I (372..383),
    # developed under T(a,b,y) = (a, (b+1)%3, 5y%31), then filled with point 384.
    def lab(p):
        a,b,y = p
        return 12*y+3*a+b
    def img(p,j):
        a,b,y = p
        return a,(b+j)%3,y*pow(5,j,31)%31
    P = []
    for i,row in enumerate(SEEDS385[:4]):
        for j in range(3):
            P.append(([img(p,j) for p in row],372+3*i+j))
    for row in SEEDS385[4:10]:
        for j in range(3):
            P.append(([img(p,j) for p in row],None))
    P.append(([img(p,j) for j in range(3) for p in SEEDS385[10]],None))
    Q = [img(p,j) for j in range(3) for p in SEEDS385[11]]
    need(sorted([lab(p) for blk,_ in P for p in blk]+[x for _,x in P if x is not None])==list(range(12,384)),'P partition')
    need(sorted((a,b) for a,b,_ in Q)==[(a,b) for a in range(4) for b in range(3)],'Q projection')
    delta = Counter()
    for blk,_ in P+[(Q,None)]:
        for (a,b,y),(c,e,u) in permutations(blk,2):
            delta[lab((a^c,(b-e)%3,(y-u)%31))] += 1
    need(len(delta)==360 and all(12<=k<372 and n==11 for k,n in delta.items()),'frame differences')
    rounds = [None]*385
    for z in range(31):
        hole = [12*z+3*r+s for r in range(4) for s in range(3)]
        for r in range(4):
            for s in range(3):
                p = 12*z+3*r+s
                rd = [[lab((a^r,(b+s)%3,(y+z)%31)) for a,b,y in blk]+([] if x is None else [x]) for blk,x in P]
                rd.append([384]+[q for q in hole if q!=p])
                rounds[p] = rd
    inf_hole = list(range(372,384))
    for r in range(4):
        for s in range(3):
            p = 372+3*r+s
            rd = [[lab((a^r,(b+s)%3,(y+z)%31)) for a,b,y in Q] for z in range(31)]
            rd.append([384]+[q for q in inf_hole if q!=p])
            rounds[p] = rd
    rounds[384] = [[12*z+3*r+s for r in range(4) for s in range(3)] for z in range(31)]+[inf_hole]
    return rounds

ROWS865 = (
    ("S", ((2,0,2),(14,0,1),(4,1,8),(3,2,13),(7,1,4),(5,1,10),(5,0,3),(10,0,11),(15,0,7),(4,0,12),(14,0,6))),
    ("S", ((11,2,9),(5,1,8),(15,2,15),(6,2,4),(5,0,13),(10,1,6),(6,0,3),(3,1,10),(8,1,12),(0,2,5),(7,1,11))),
    ("S", ((10,1,4),(4,1,16),(10,1,15),(12,2,9),(15,0,13),(7,2,12),(14,1,6),(14,0,10),(8,1,11),(15,0,3),(0,0,14))),
    ("S", ((0,1,9),(3,0,4),(14,2,8),(15,0,16),(5,2,15),(11,2,2),(1,2,14),(2,2,10),(5,2,11),(11,1,7),(15,0,12))),
    ("S", ((6,2,1),(14,1,13),(4,2,9),(8,2,2),(1,1,4),(8,0,8),(7,2,3),(1,2,7),(5,1,11),(11,2,12),(7,1,10))),
    ("S", ((15,1,8),(0,0,13),(2,0,1),(1,0,16),(6,1,15),(1,1,9),(4,1,11),(13,2,12),(4,2,3),(8,0,10),(13,0,14))),
    ("F", ((11,1,13),(5,2,8),(12,2,4),(4,1,15),(5,0,16),(15,0,2),(14,1,10),(9,0,5),(14,2,11),(5,1,14),(9,0,3),(7,0,7))),
    ("F", ((14,0,9),(12,0,15),(9,1,8),(5,2,16),(1,0,13),(15,1,4),(7,2,6),(0,0,12),(13,1,14),(4,2,10),(0,1,11),(12,2,3))),
    ("H", ((5,2,13),(0,0,9),(2,2,1),(10,2,3),(10,2,10),(2,1,11))),
    ("Q", ((2,0,15),(5,0,11),(0,1,9),(1,1,12),(0,2,13),(1,2,3))),
)

ROWS1585 = (
    ("S", ((7,0,16),(4,0,20),(5,0,42),(1,2,43),(4,1,18),(5,0,33),(1,0,32),(7,0,4),(6,1,6),(0,0,7),(3,0,45))),
    ("S", ((5,2,13),(0,0,17),(6,2,53),(2,2,42),(5,2,3),(1,1,33),(2,2,46),(3,1,7),(5,1,23),(0,0,34),(2,0,49))),
    ("S", ((6,1,52),(6,0,2),(3,0,14),(2,0,11),(0,1,58),(6,2,18),(1,2,47),(0,1,31),(2,2,15),(3,2,46),(4,2,35))),
    ("S", ((4,2,12),(2,1,2),(3,0,23),(0,1,15),(6,0,34),(1,1,5),(7,1,30),(3,0,55),(4,2,1),(4,2,40),(7,2,31))),
    ("F", ((7,2,38),(5,1,60))),
    ("F", ((2,1,24),(7,1,4))),
    ("Q", ((2,2,2),(7,0,44))),
    ("Q", ((4,1,56),(1,2,14))),
)

def two_maps(v):
    # S rows acquire one point in the extra hole. Q rows supply that hole's rounds.
    small = v == 865
    need(v in (865,1585),'two-map order')
    q,h,w,m,seeds = (17,48,48,8,ROWS865) if small else (61,24,120,30,ROWS1585)
    n = h*q
    def image(x,j,second):
        a,b,y = x
        if small:
            return (a+j*(2 if second else 4))%16,b,y*pow(9,j,17)%17
        if j%2:
            a = (0,2,1,3,4,6,5,7)[a] ^ (4 if second else 0)
        return a,(b+j)%3,y*pow(4,j,61)%61
    def combine(x,t,sign=1):
        a,b,y = x
        r,s,z = t
        u = (a+sign*r)%16 if small else a^r
        return h*((y+sign*z)%q)+3*u+(b+sign*s)%3
    P = []
    Q = [[] for _ in range(w//h)]
    for kind,row in seeds:
        period = m if kind=='S' else m*len(row)//12
        for j in range(period):
            B = [image(x,i,kind=='Q') for i in range(j,m,period) for x in row]
            if kind=='Q':
                Q[0 if small else j].append(B)
            else:
                P.append((B,n+len(P) if kind=='S' else None))
    need(sorted([combine(x,(0,0,0)) for B,_ in P for x in B]+
                [i for _,i in P if i is not None])==list(range(h,v-1)),'P')
    for batch in Q:
        need(sorted(3*a+b for B in batch for a,b,y in B)==list(range(h)),'Q')
    diff = Counter(combine(x,t,-1) for B in [B for B,_ in P]+sum(Q,[])
                   for x,t in permutations(B,2))
    need(diff=={d:11 for d in range(h,n)},'two-map differences')
    rounds = [[] for _ in range(v)]
    for t in product(range(h//3),range(3),range(q)):
        i = combine((0,0,0),t)
        rounds[i] = [[combine(x,t) for x in B]+([] if e is None else [e]) for B,e in P]
        for c,batch in enumerate(Q):
            rounds[n+h*c+i%h].extend([combine(x,t) for x in B] for B in batch)
    for z in range(q+1):
        size = w if z==q else h
        labels = list(range(h*z,h*z+size))
        if small:
            # field(49) encodes real part first in the low digit. Swap digits here.
            labels.append(v-1)
            labels = [labels[7*(u%7)+u//7] for u in range(49)]
        else:
            labels.insert(0,v-1)
        add,_ = field(size+1)
        base_blocks = cyclo(size+1)
        for s,bye in enumerate(labels):
            rounds[bye].extend([labels[add(u,s)] for u in B] for B in base_blocks)
    return rounds

ROWS1081 = (
    ("S", ((1,1,3),(0,0,2),(0,0,22),(1,0,14),(0,1,11),(3,2,41),(1,0,16),(3,1,26),(1,0,32),(1,1,30),(1,1,29))),
    ("S", ((0,0,26),(3,0,25),(0,2,16),(3,0,6),(3,2,24),(2,2,27),(2,1,23),(0,0,39),(0,2,35),(0,1,2),(1,1,1))),
    ("S", ((3,1,5),(3,2,1),(1,1,13),(3,1,36),(2,1,29),(1,2,7),(1,1,24),(3,2,9),(3,1,31),(0,1,39),(3,0,30))),
    ("S", ((3,1,32),(2,0,1),(1,0,3),(2,2,39),(1,0,15),(3,2,16),(1,1,17),(0,0,37),(2,0,8),(1,1,11),(0,2,19))),
    ("F_full", ((1,2,22),(0,1,33),(0,1,38),(1,0,8),(2,0,24),(2,1,16),(1,0,26),(0,1,36),(3,0,31),(3,2,5),(2,2,15),(2,2,42))),
    ("F_half", ((3,1,18),(3,2,3),(1,2,5),(2,2,10),(0,2,12),(1,0,11))),
    ("F_half", ((1,1,21),(2,2,2),(0,2,11),(3,0,20),(0,2,18),(0,0,5))),
    ("F_half", ((1,2,12),(1,0,1),(1,1,28),(2,0,18),(1,2,21),(0,0,20))),
    ("F_half", ((0,2,7),(2,2,20),(2,0,14),(3,0,10),(2,2,9),(3,1,4))),
    ("F_third", ((1,1,7),(3,0,4),(2,2,5),(0,1,3))),
    ("Q", ((0,0,36),(1,0,24),(2,1,23),(3,2,8))),
)
LAYERS1081 = (
    "0011101010000010100101000110110010010010000100111001101000010000011101110000111100000010",
    "0101111011101110101001001001101000101111000101111000000101000001011101100001100101100011",
)

def double43():
    # Frame of type 24^43 48^1 over G = (Z/2)^2 x Z/3 x Z/43 with colour bit c,
    # built by doubling a 12^43 24^1 frame with two 88-bit strings, then filled
    # with GF(25) (x^2=2) and GF(49) (x^2=-1) coset designs using * = 1080.
    sig = (0,2,1,3)
    def lab(a,b,y,c):
        return 24*y+6*a+2*b+c
    def img(x,e,is_q):
        a,b,y = x
        if e%2:
            a = sig[a]
        if is_q:
            b = (b+e)%3
        return a,b,y*pow(7,e,43)%43
    offsets = []
    pos = 0
    for _,row in ROWS1081:
        offsets.append(pos)
        pos += len(row)
    need(pos==88 and all(len(s)==88 for s in LAYERS1081),'1081 seed length')
    P = [[],[]]
    Q = {(0,0):[],(0,1):[],(1,0):[],(1,1):[]}
    for h in (0,1):
        bits = [int(ch) for ch in LAYERS1081[h]]
        for idx,(kind,row) in enumerate(ROWS1081):
            off = offsets[idx]
            is_q = kind=='Q'
            if kind in ('S','F_full'):
                d,shifts = 6,(0,)
            elif kind=='F_half':
                d,shifts = 3,(0,3)
            else:
                d,shifts = 2,(0,2,4)
            for e in range(d):
                for w in (0,1):
                    fin = []
                    for k,x in enumerate(row):
                        b0 = bits[off+k]
                        for sh in shifts:
                            a,b,y = img(x,e+sh,is_q)
                            c = b0^w^(h if kind=='F_half' and sh==3 else 0)
                            fin.append((a,b,y,c))
                    extra = None
                    if kind=='S':
                        r = idx if h==0 else (3,0,1,2)[idx]
                        u = w if h==0 else w^int(idx==2)
                        extra = 1032+12*r+2*e+u
                    if is_q:
                        Q[h,e].append(fin)
                    else:
                        P[h].append((fin,extra))
    for h in (0,1):
        need(len(P[h])==88,'P_h size')
        pts = [lab(*p) for fin,_ in P[h] for p in fin]+[x for _,x in P[h] if x is not None]
        need(sorted(pts)==list(range(24,1080)),'P_h partition')
        for e in (0,1):
            need(len(Q[h,e])==2,'Q_he size')
            need(sorted(6*a+2*b+c for blk in Q[h,e] for a,b,y,c in blk)==list(range(24)),'Q_he projection')
    delta = Counter()
    near = Counter()
    for h in (0,1):
        for fin,x in P[h]:
            need(len({y for _,_,y,_ in fin})==len(fin),'P_h distinct y')
            for (a,b,y,c),(a2,b2,y2,c2) in permutations(fin,2):
                delta[a^a2,(b-b2)%3,(y-y2)%43,c,c2] += 1
            if x is not None:
                for _,_,_,c in fin:
                    near[x,c] += 1
        for e in (0,1):
            for fin in Q[h,e]:
                need(len({y for _,_,y,_ in fin})==12,'Q_he distinct y')
                for (a,b,y,c),(a2,b2,y2,c2) in permutations(fin,2):
                    delta[a^a2,(b-b2)%3,(y-y2)%43,c,c2] += 1
    need(len(delta)==2016 and all(k[2] and n==11 for k,n in delta.items()),'1081 frame differences')
    need(len(near)==96 and set(near.values())=={11},'1081 neighbours in I')
    rounds = [[] for _ in range(1081)]
    for t in range(43):
        for r in range(4):
            for s in range(3):
                for h in (0,1):
                    rounds[24*t+6*r+2*s+h] = [
                        [lab(a^r,(b+s)%3,(y+t)%43,c) for a,b,y,c in fin]+([] if x is None else [x])
                        for fin,x in P[h]
                    ]
    for e in (0,1):
        for r in range(4):
            for s in range(3):
                for h in (0,1):
                    rounds[1032+24*e+6*r+2*s+h] = [
                        [lab(a^r,(b+s)%3,(y+t)%43,c) for a,b,y,c in fin]
                        for t in range(43) for fin in Q[h,e]
                    ]
    add25,_ = field(25)
    fill25 = cyclo(25)
    for y in range(43):
        local = list(range(24*y,24*y+24))+[1080]
        for s,bye in enumerate(local):
            rounds[bye].extend([local[add25(u,s)] for u in B] for B in fill25)
    add49,_ = field(49)
    fill49 = cyclo(49)
    local_I = list(range(1032,1080))+[1080]
    for s,bye in enumerate(local_I):
        rounds[bye].extend([local_I[add49(u,s)] for u in B] for B in fill49)
    return rounds

def cases():
    b=base()
    controls(b)
    c=list(cyclic(133))
    d=base145()
    yield 85,b,0
    yield 145,d,0
    yield 133,c,0
    yield 217,cyclic(217),0
    yield 505,cyclic(505),0
    yield 817,cyclic(817),0
    yield 1057,cyclic(1057),0
    yield 253,shear_frame(253),0
    yield 265,shear_frame(265),0
    yield 385,affine32(),0
    for v in (865,1585):
        yield v,two_maps(v),0
    for q in 19,29,89:
        yield 36*q+1,mixed36(q),0
    for v in 1141,3241,6289:
        yield v,half_orbit_frame(v),0
    for n in 1,2:
        yield 720*n+1,affine20(n),0
    yield 1081,double43(),0
    for v in 1633,1717,1837:
        yield v,colours(v),0
    for small in b,c:
        yield 13*len(small),product13(small),0
    for m in 16,17:
        yield 12*(13*m+7)+1,trunc(m,b),0
    for small,qs in [(b,(109,121,157,277)),(c,(181,193,229)),(d,(193,))]:
        for q in qs:
            yield 12*q+len(small),extend(q,small),q*(q-len(small))
    yield 12*493+349,ring493(),493*(493-349)

if __name__=='__main__':
    done=set()
    for v,rounds,repeated in cases():
        report(v,rounds,repeated)
        done.add((v-1)//12)
    need(done==set(PRINTED),'case count')
    print('Verified t =',sorted(done))
    print('Other entries in Table 6 =',sorted(set(PRINTED)-done))
