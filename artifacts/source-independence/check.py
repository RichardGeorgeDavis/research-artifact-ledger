"""Exact finite games. Python 3.10+, no packages."""
from functools import lru_cache
from itertools import combinations, product

if not __debug__:
    raise RuntimeError('Assertions required')
values = ('123', '213', '132', '231')
path = ('AB', 'BC', 'CD', 'DE')
ring = path + ('EA',)
states = [(v, t, edge) for v in values for t in range(2)
          for edge in ('', *(ring if t else path))]
start = (1 << len(states)) - 1
cards = [(s, i) for s in 'ABCDE' for i in range(4)]


def mask(f):
    return sum(1 << k for k, (v, t, e) in enumerate(states) if f(v, t, e))


def answers(s, i):
    return [mask(lambda v, t, e: s in e or (t if i == 3 else int(v[i])) == d)
            for d in ((0, 1) if i == 3 else (1, 2, 3))]


replies = {q: answers(*q) for q in cards}
clean = mask(lambda v, t, e: not e)
targets = {
    'origin': lambda v, t: t,
    'data': lambda v, t: v,
    'both': lambda v, t: (v, t)
}


def minimum(task, refuse=False, menu=cards, initial=start):
    f = targets[task]
    outcomes = [mask(lambda v, t, e: f(v, t) == label)
                for label in {f(v, t) for v, t, e in states}]

    @lru_cache(None)
    def win(pool, depth):
        if (refuse and not pool & clean) or any(pool & m == pool for m in outcomes):
            return True
        if depth == 0:
            return False
        moves = set()
        for q in menu:
            children = {pool & r for r in replies[q]} - {0}
            if pool not in children:
                moves.add(tuple(sorted(children, key=lambda x: (-x.bit_count(), x))))
        for children in sorted(moves, key=lambda c: (c[0].bit_count(), c)):
            if all(win(c, depth-1) for c in children):
                return True
        return False

    for d in range(16):
        if win(initial, d):
            return d
    raise ValueError('depth limit')


def fixed(task, refuse=False):
    # For a single target field use only its own questions. Other fields
    # can be held constant in the indistinguishable pair.
    menu = [q for q in cards if (q[1] == 3) == (task == 'origin')]
    tests = set()
    f = targets[task]
    for (v,t,e), (w,u,g) in combinations(states, 2):
        if f(v,t) == f(w,u) or (refuse and e and g):
            continue
        tests.add(sum(1 << k for k,(s,i) in enumerate(menu)
                      if s not in e+g and (t != u if i == 3 else v[i] != w[i])))
    for size in range(len(menu)+1):
        for subset in combinations(range(len(menu)), size):
            m = sum(1 << k for k in subset)
            if all(m & z for z in tests):
                return ''.join(s+('?' if i == 3 else str(i+1)) for s,i in (menu[k] for k in subset))
    raise ValueError('no plan')


if __name__ == '__main__':
    for safe in (False, True):
        for task in ('origin', 'data', 'both'):
            q = ''.join(fixed(k,safe) for k in (('data','origin') if task=='both' else [task]))
            print('refuse' if safe else 'decide', task, len(q)//2, q, minimum(task,safe))
    for bit in (0,1):
        print('known',bit,minimum('data',initial=mask(lambda v,t,e:t==bit)))
    assert minimum('origin', menu=[q for q in cards if q[1]==3]) == 4
    assert minimum('both')==6 and minimum('both',True)==5
    assert minimum('data')==5 and minimum('data',True)==3
    assert minimum('origin',True)==2
    assert [len(fixed(t))//2 for t in ('origin','data')]==[5,10]
    assert [len(fixed(t,True))//2 for t in ('origin','data')]==[2,4]
    print('PASS')
