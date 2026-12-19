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
    # A digit has a byte of the state: mines still needed, then safe cells still needed. Both start in 1..7,
    # so each fits three bits and bit 3 of either half shows a need gone below zero.
    sig = {}
    start = guard = 0
    j = 1
    for m, d in dict(cons).items():
        start += (d | m.bit_count() - d << 4) * j
        guard += 136 * j
        while m:
            b = m & -m
            m ^= b
            sig[b] = sig.get(b, 0) + j
        j <<= 8
    free -= len(sig)
    size = {}
    for s in sig.values():
        size[s] = size.get(s, 0) + 1
    # Forward: state -> reachable mine totals, as a bitset. Close the lowest open digit next.
    layer = {start: 1}
    steps = []
    edge = 0
    while size:
        x = edge or next(iter(size))
        j = x & -x
        for c in [c for c in size if c & j]:
            n = size.pop(c)
            edge |= c
            steps.append((layer, n, c))
            x = n * c << 4
            new = {}
            for v in range(n + 1):
                for s, f in layer.items():
                    s -= x
                    if not s & guard:
                        new[s] = new.get(s, 0) | f << v
                x -= 15 * c
            layer = new
        edge ^= j
    # Backward: keep the totals that can still end at exactly M, and note each class's fewest and most mines.
    good = layer[0] & (2 << T) - 1
    if T > free:
        good = good >> T - free << T - free
    if free:
        if good == 1 << T:
            safe += free
        elif T >= free and good == 1 << T - free:
            mines += free
    back = {0: good}
    for layer, n, c in reversed(steps):
        new = {}
        low = n
        high = 0
        x = n * c << 4
        for v in range(n + 1):
            for s, b in back.items():
                s += x
                if s in layer and layer[s] & (b := b >> v):
                    new[s] = new.get(s, 0) | b
                    high = v
                    if v < low:
                        low = v
            x -= 15 * c
        back = new
        if not high:
            safe += n
        elif low == n:
            mines += n
    return mines, safe


UNKNOWN = bytes.maketrans(b'012345678?\n', b'00000000010')
ZERO = bytes.maketrans(b'012345678?\n', b'10000000000')
DIGIT = bytes.maketrans(b'012345678?\n', b'01111111100')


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
