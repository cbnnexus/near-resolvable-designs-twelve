"""Reconstruct and check twenty-six near-resolvable designs. Python 3.10+."""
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
    for q in 19,29,89:
        yield 36*q+1,mixed36(q),0
    for v in 1141,3241,6289:
        yield v,half_orbit_frame(v),0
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
    need(len(done)==26,'case count')
    print('Verified t =',sorted(done))
    print('Other entries in Table 6 =',sorted(set(PRINTED)-done))
