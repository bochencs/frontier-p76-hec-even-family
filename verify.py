from collections import deque
from itertools import combinations


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit


def inequality(width):
    length = 2 * width + 1
    base = 1 << length
    defect = base << 1
    middle = 1 << width
    last = base >> 1
    left, right = [], []
    for index in range(length):
        start = index * width % length
        window = sum(1 << ((start + offset) % length) for offset in range(width))
        left.append(window | base | (defect if window & last or index == 0 else 0))
        right.append(window | (defect if window & last and index != length - 1 else 0))
    return left + [base | defect | middle], right + [base | defect, base | middle]


def contract(word, length):
    flag = 1 << length
    ring = word & (flag - 1)
    if ring == flag - 1:
        return flag * (3 if word & flag else 1)
    output = 0
    if word & flag:
        prefix = suffix = 0
        while ring & (1 << prefix):
            prefix += 1
        while ring & (flag >> (suffix + 1)):
            suffix += 1
        ring &= ((flag >> suffix) - 1) ^ ((1 << prefix) - 1)
        if (prefix + suffix) % 2 == 0:
            output = flag if prefix % 2 else 2 * flag
    for start in range(length):
        if ring & (1 << start) and not ring & (1 << ((start - 1) % length)):
            run = 1
            while ring & (1 << ((start + run) % length)):
                run += 1
            if run % 2:
                output |= 1 << start
    return output


def occurrence(terminal, cuts):
    return sum(1 << index for index, cut in enumerate(cuts) if terminal & cut)


def verify_map(left, right, terminals):
    table = [contract(word, len(left) - 1) for word in range(1 << len(left))]
    inputs = set()
    for terminal in bits(terminals):
        word = occurrence(terminal, left)
        require(table[word] == occurrence(terminal, right), ('boundary', terminal))
        inputs.add(word)
    require(len(inputs) == terminals.bit_count(), 'merged inputs')
    edges = 0
    for word, image in enumerate(table):
        require(0 <= image < 1 << len(right), 'image range')
        for bit in bits(word):
            require((image ^ table[word ^ bit]).bit_count() <= 1, ('edge', word, bit))
            edges += 1
    return edges


def entropy(cut, support, heavy, excess):
    mass = (cut & support).bit_count() + (excess if cut & heavy else 0)
    return min(mass, support.bit_count() + excess - mass)


def character(support, heavy, excess, column):
    total = 0
    cut = support
    while cut:
        sign = (-1) ** ((cut & column).bit_count())
        total += sign * entropy(cut, support, heavy, excess)
        cut = (cut - 1) & support
    return total


def predicted_quartets(width):
    length = 2 * width + 1
    base = 1 << length
    defect = base << 1
    middle = 1 << width
    result = set()
    for first, second, third in combinations(range(length), 3):
        if max(second - first, third - second, length + first - third) <= width:
            result.add(base | (1 << first) | (1 << second) | (1 << third))
    for low in range(width):
        for high in range(width):
            subset = defect | (1 << low) | (1 << (width + 1 + high))
            result.add(subset | middle)
            if high < low:
                result.add(subset | base)
    return result


def dense_check(stars, parties, exponent):
    omitted = 3 << (parties - 1)
    purifier = 1 << (parties - 2)
    columns = [mask for mask in range(1, 2 << parties) if not mask & purifier and mask != omitted]
    require(len(columns) == len(stars), 'minor size')
    matrix = [[entropy(mask, *star) for mask in columns] for star in stars]
    determinant = 1
    previous = 1
    for index in range(len(columns)):
        pivot = next(row for row in range(index, len(columns)) if matrix[row][index])
        if pivot != index:
            matrix[index], matrix[pivot] = matrix[pivot], matrix[index]
            determinant *= -1
        leading = matrix[index][index]
        for row in matrix[index + 1:]:
            factor = row[index]
            for column in range(index + 1, len(columns)):
                numerator = leading * row[column] - factor * matrix[index][column]
                row[column], remainder = divmod(numerator, previous)
                require(not remainder, 'inexact division')
        previous = leading
    require(abs(determinant * previous) == 1 << exponent, 'dense determinant')


def verify_rank(left, right, terminals):
    def gap(support, heavy=0, excess=0):
        return (sum(entropy(cut, support, heavy, excess) for cut in left)
                - sum(entropy(cut, support, heavy, excess) for cut in right))

    pivots = set()
    stars = []
    exceptional = set()
    diagonal = {}
    exponent = 0
    for support in range(1, terminals + 1):
        size = support.bit_count()
        if size % 2:
            continue
        if size == 4 and gap(support):
            require(gap(support) == 2, ('quartet', support))
            exceptional.add(support)
            continue
        excess = max(0, size - 4)
        heavy = next((bit for bit in bits(support) if gap(support, bit, excess) == 0), None)
        require(heavy is not None, ('no star', support))
        if size not in diagonal:
            diagonal[size] = character(support, heavy, excess, support)
        require(diagonal[size] == (-2 if size == 2 else 4), ('diagonal', size))
        exponent += abs(diagonal[size]).bit_length() - 1 - size
        pivots.add(support)
        stars.append((support, heavy, excess))

    require(exceptional == predicted_quartets(len(left) // 2 - 1), 'quartet classification')
    root = min(exceptional)
    queue = deque([root])
    visited = {root}
    while queue:
        parent = queue.popleft()
        for added in bits(terminals ^ parent):
            support = parent | added
            columns = [support ^ bit for bit in bits(support)]
            targets = [col for col in columns if col in exceptional and col not in visited]
            if not targets or sum(col in exceptional for col in columns) != 2:
                continue
            child, = targets
            require(gap(support, added, 1) == 0, ('tree star', support, added))
            for column in columns:
                expected = -4 if column == parent else 4
                require(character(support, added, 1, column) == expected, ('tree pivot', column))
            require(all(col in pivots or col in (child, root) for col in columns), 'order')
            exponent += 2 - support.bit_count()
            pivots.add(child)
            stars.append((support, added, 1))
            visited.add(child)
            queue.append(child)
    require(visited == exceptional, 'disconnected quartets')
    require(len(pivots) == (terminals + 1) // 2 - 2, 'rank')
    parties = terminals.bit_count() - 1
    dimension = 1 << parties
    exponent += parties * (dimension // 2) - 2 - 1
    expected = 3 * dimension // 2 - 2 - parties * (parties + 1) // 2 - len(exceptional)
    require(exponent == expected and exponent >= 0, 'ordinary minor')
    require(len(stars) == len(pivots), 'witness count')
    if parties <= 8:
        dense_check(stars, parties, exponent)
    return len(exceptional), len(pivots), exponent


def main():
    for parties in range(6, 15, 2):
        terminals = (1 << (parties + 1)) - 1
        left, right = inequality(parties // 2 - 1)
        cuts = [min(cut, terminals ^ cut) for cut in left + right]
        require(0 not in cuts and len(set(cuts)) == len(cuts), 'cut collision')
        edges = verify_map(left, right, terminals)
        exceptional, rank, exponent = verify_rank(left, right, terminals)
        print(f'N={parties} edges={edges} exceptional={exceptional} rank={rank} abs_det=2^{exponent}')


if __name__ == '__main__':
    main()
