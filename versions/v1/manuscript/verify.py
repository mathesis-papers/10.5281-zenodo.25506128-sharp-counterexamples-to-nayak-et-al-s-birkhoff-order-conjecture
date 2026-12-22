"""Check both examples, sizes 1–3 and singleton diagonals at size 4."""

from itertools import combinations_with_replacement, product


def subsets(values):
    values = tuple(values)
    return (frozenset(value for index, value in enumerate(values) if mask >> index & 1)
            for mask in range(1 << len(values)))


def lattice(size, diamond=False):
    elements = range(size)
    le = {(left, right): left <= right and not (diamond and (left, right) == (1, 2))
          for left, right in product(elements, repeat=2)}
    meet = {(left, right): max(value for value in elements if le[value, left] and le[value, right])
            for left, right in product(elements, repeat=2)}
    return elements, le, meet


def strong_joins(elements, le, meet, single=False):
    pairs = tuple(combinations_with_replacement(elements, 2))
    domains = []
    for left, right in pairs:
        if single and left == right:
            domains.append([frozenset({left})])
            continue
        choices = subsets(elements)
        domains.append([choice for choice in choices if choice and (not le[left, right] or right in choice)
                        and (le[right, left] or left not in choice)])
    for entries in product(*domains):
        join = dict(zip(pairs, entries))
        join.update({(right, left): join[left, right] for left, right in pairs})
        yield join


def valid(elements, le, meet, join):
    for left, right in product(elements, repeat=2):
        outputs = join[left, right]
        if (not outputs or outputs != join[right, left] or
                (left == right and left not in outputs) or
                left not in {meet[left, value] for value in outputs} or
                left not in join[left, meet[left, right]] or
                (right in outputs and not le[left, right])):
            return False
    for left, center, right in product(elements, repeat=3):
        if (set().union(*(join[value, right] for value in join[left, center])) !=
                set().union(*(join[left, value] for value in join[center, right]))):
            return False
    return True


def convex_subhyperlattices(elements, le, meet, join):
    return [part for part in subsets(elements) if part and all(
        meet[left, right] in part and join[left, right] <= part and all(
            value in part for value in elements if le[left, value] and le[value, right])
        for left, right in product(part, repeat=2))]


def order(le, family):
    return {(lower, upper): (all(any(le[low, up] for up in upper) for low in lower)
                             and all(any(le[low, up] for low in lower) for up in upper))
            for lower, upper in product(family, repeat=2)}


def bounds(family, precedes, left, right):
    lowers = [part for part in family if precedes[part, left] and precedes[part, right]]
    uppers = [part for part in family if precedes[left, part] and precedes[right, part]]
    return ([part for part in lowers if all(precedes[other, part] for other in lowers)],
            [part for part in uppers if all(precedes[part, other] for other in uppers)])


def main():
    elements, le, meet = lattice(3)
    join = {(left, right): frozenset({max(left, right)}) for left, right in product(elements, repeat=2)}
    join.update({(0, 0): frozenset({0, 1}), (0, 1): frozenset({1, 2}), (1, 0): frozenset({1, 2})})
    assert valid(elements, le, meet, join)
    family = convex_subhyperlattices(elements, le, meet, join)
    precedes = order(le, family)
    assert not any(precedes[part, frozenset({1})] and precedes[part, frozenset(elements)] for part in family)
    print(f'Three-element example: {len(family)} convex subhyperlattices; specified pair has no common lower bound.')

    elements, le, meet = lattice(5, diamond=True)
    join = {}
    for left, right in product(elements, repeat=2):
        sup = min(value for value in elements if le[left, value] and le[right, value])
        join[left, right] = frozenset({sup, 4} if sup == 3 and left != right else {sup})
    assert valid(elements, le, meet, join)
    family = convex_subhyperlattices(elements, le, meet, join)
    precedes = order(le, family)
    assert bounds(family, precedes, frozenset({3}), frozenset(elements)) == ([], [frozenset({3, 4})])
    assert all(precedes[frozenset({0,i}), upper] for i in (1,2)
               for upper in (frozenset({3}), frozenset(elements)))
    print(f'Five-element example: {len(family)} convex subhyperlattices; specified pair has no greatest lower bound.')
    for size in (1, 2, 3):
        elements, le, meet = lattice(size)
        candidates = associative = nonlattice = 0
        for join in strong_joins(elements, le, meet):
            candidates += 1
            if not valid(elements, le, meet, join):
                continue
            associative += 1
            family = convex_subhyperlattices(elements, le, meet, join)
            precedes = order(le, family)
            if any(tuple(map(len, bounds(family, precedes, left, right))) != (1, 1)
                   for left, right in combinations_with_replacement(family, 2)):
                nonlattice += 1
        print(f'{size}-element chain: {candidates} candidates, '
              f'{associative} strong hyperjoins, {nonlattice} nonlattices.')
        assert (nonlattice == 0) == (size < 3)
    elements = range(3)
    le = {(left, right): left == right or left == 0 for left, right in product(elements, repeat=2)}
    meet = {(left, right): left if left == right else 0 for left, right in product(elements, repeat=2)}
    strong = sum(valid(elements, le, meet, join) for join in strong_joins(elements, le, meet))
    assert strong == 0
    print('Three-element fork: no strong hyperjoin.')
    for diamond in (False, True):
        elements, le, meet = lattice(4, diamond)
        count = 0
        for join in strong_joins(elements, le, meet, single=True):
            if not valid(elements, le, meet, join):
                continue
            count += 1
            family = convex_subhyperlattices(elements, le, meet, join)
            precedes = order(le, family)
            for left, right in combinations_with_replacement(family, 2):
                assert all(len(b) == 1 for b in bounds(family, precedes, left, right))
        shape = 'square' if diamond else 'chain'
        print(f'Four-element {shape}: {count} strong tables with singleton diagonals, all lattice orders.')


if __name__ == '__main__':
    main()
