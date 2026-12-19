# Minesweeper sure cells: bitboard deductions, then a forward and backward pass over a digit frontier.
from os import O_CREAT, O_TRUNC, O_WRONLY, _exit, environ, listdir, open, read, write


def solve(text, R, C, M):
    # One bit per character, newlines included, so a row is w bits and the newline column is a guard.
    w = C + 1
    w1 = w + 1
    U = int(text.translate(UNKNOWN), 2)
    Z = int(text.translate(ZERO), 2)
    Z |= Z << 1 | Z >> 1
    Z = (Z | Z << w | Z >> w) & U
    safe = Z.bit_count()
    U ^= Z
    F = U | U << 1 | U >> 1
    F = (F | F << w | F >> w) & int(text.translate(DIGIT), 2)
    K = 7 | 5 << w | 7 << 2 * w
    last = R * w - 1
    cons = []
    while F:
        p = F.bit_length() - 1
        F ^= 1 << p
        cons.append((K << p >> w1 & U, text[last - p] - 48))
    # Single-digit deductions to a fixpoint.
    found = 0
    again = True
    while again:
        again = False
        rest = []
        for m, d in cons:
            d -= (m & found).bit_count()
            m &= U
            if m:
                if not d:
                    safe += m.bit_count()
                    U ^= m
                    again = True
                elif d == m.bit_count():
                    found |= m
                    U ^= m
                    again = True
                else:
                    rest.append((m, d))
        cons = rest
    mines = found.bit_count()
    T = M - mines
    free = U.bit_count()
    if not cons:
        if T == 0:
            safe += free
        elif T == free:
            mines += free
        return mines, safe
    # Cells that touch the same digits form one class.
    cons = list(dict(cons).items())
    sig = {}
    j = 1
    for m, d in cons:
        while m:
            b = m & -m
            m ^= b
            sig[b] = sig.get(b, 0) | j
        j += j
    free -= len(sig)
    size = {}
    for s in sig.values():
        size[s] = size.get(s, 0) + 1
    left = [[s for s in size if s >> j & 1] for j in range(len(cons))]
    todo = set(range(len(cons)))
    slot = {}
    spare = []
    top = 0
    layer = {0: 1}
    steps = []
    while todo:
        # Close next the digit with the fewest classes still to place, open digits first.
        j = min(todo, key=lambda j: (len(left[j]) - (j in slot), j))
        for c in sorted(left[j], key=int.bit_count, reverse=True):
            n = size[c]
            init = one = none = 0
            close = -1
            freed = []
            x = c
            while x:
                i = x.bit_length() - 1
                x ^= 1 << i
                q = slot.get(i)
                if q is None:
                    if spare:
                        q = spare.pop()
                    else:
                        q = top
                        top += 10
                    slot[i] = q
                    m, d = cons[i]
                    init += d << q | m.bit_count() - d << q + 5
                one += 1 << q
                none += 32 << q
                left[i].remove(c)
                if not left[i]:
                    close = q
                    freed.append(q)
                    todo.discard(i)
                    del slot[i]
            spare += freed
            G = GUARD & (1 << top) - 1
            go = [init - v * one - (n - v) * none for v in range(n + 1)]
            steps.append((layer, n, init, close, go))
            new = {}
            if close >= 0:
                for s, f in layer.items():
                    v = s + init >> close & 15
                    if v <= n:
                        s += go[v]
                        if not s & G:
                            new[s] = new.get(s, 0) | f << v
            else:
                for s, f in layer.items():
                    for v in range(n + 1):
                        t = s + go[v]
                        if not t & G:
                            new[t] = new.get(t, 0) | f << v
            layer = new
    good = layer[0] & (2 << T) - 1
    if T > free:
        good = good >> T - free << T - free
    if free:
        if good == 1 << T:
            safe += free
        elif T >= free and good == 1 << T - free:
            mines += free
    back = {0: good}
    for layer, n, init, close, go in reversed(steps):
        new = {}
        low = n
        high = 0
        for s, f in layer.items():
            a = 0
            if close >= 0:
                v = s + init >> close & 15
                r = (v,) if v <= n else ()
            else:
                r = range(n + 1)
            for v in r:
                b = back.get(s + go[v], 0) >> v
                if b & f:
                    a |= b
                    if v < low:
                        low = v
                    if v > high:
                        high = v
            if a:
                new[s] = a
        back = new
        if not high:
            safe += n
        elif low == n:
            mines += n
    return mines, safe


UNKNOWN = bytes.maketrans(b'012345678?\n', b'00000000010')
ZERO = bytes.maketrans(b'012345678?\n', b'10000000000')
DIGIT = bytes.maketrans(b'012345678?\n', b'01111111100')
GUARD = int('10000' * 400, 2)


def main():
    folder = environ.get('MAKEFUN_INPUT_DIR') or '/input'
    for name in listdir(folder):
        if name.endswith('.in'):
            break
    fd = open(folder + '/' + name, 0)
    data = b''
    while part := read(fd, 65536):
        data += part
    p = data.index(b'\n') + 1
    out = []
    for _ in range(int(data[:p])):
        e = data.index(b'\n', p) + 1
        R, C, M = map(int, data[p:e].split())
        p = e + R * C + R
        out.append('%d %d\n' % solve(data[e:p], R, C, M))
    folder = environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    fd = open(folder + '/' + name[:-3] + '.out', O_WRONLY | O_CREAT | O_TRUNC, 0o644)
    write(fd, ''.join(out).encode())
    _exit(0)


main()
