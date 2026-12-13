import enum
import itertools
import numpy
import operator
from matplotlib import pyplot

class Direction(enum.Enum):
    ASC = enum.auto()
    DESC = enum.auto()

def comp(lhs: int, rhs: int) -> int:
    if lhs < rhs:
        return 1
    if rhs < lhs:
        return -1
    return 0

def pairwise_order(sequence):
    return [comp(lhs, rhs) for lhs, rhs in itertools.pairwise(sequence)]

def unique(iterable):
    return [group[0] for group in itertools.groupby(iterable)]

def compute_reve(sequence):
    return len(unique(pairwise_order(unique(sequence)))) - 1

def split_sequence(sequence):
    """
    Split the sequence into two collections:
    - Ascending sections of the sequence
    - Descending sections of the sequence

    The goal is to make it easier to display both parts in different colors.
    """
    ascending = []
    descending = []

    direction = Direction.ASC  # Assume ascending first
    run = []

    for current, next in itertools.pairwise(enumerate(sequence)):
        if current[1] < next[1]:
            if direction == Direction.DESC:
                descending.append(unique(run))
                run = []
            direction = Direction.ASC
            run.extend([current, next])
        elif current[1] > next[1]:
            if direction == Direction.ASC:
                ascending.append(unique(run))
                run = []
            direction = Direction.DESC
            run.extend([current, next])
        else:
            if direction == Direction.ASC:
                run.extend([current, next])
            else:
                run.extend([current, next])

    if run:
        if direction == Direction.ASC:
            ascending.append(unique(run))
        else:
            descending.append(unique(run))

    return ascending, descending


fig, axis = pyplot.subplots()
axis_right = axis.twinx()

sequence = [6, 8+5, 8, 4, 10+5, 10, 2, 12+5, 11, 1, 11+5, 7, 3, 9+5, 9, 5, 7+5]
for idx, value in enumerate(sequence):
    if 6 < value <= 6 + 5:
        color = "lightcoral"
    else:
        color = "tab:blue"
    pyplot.scatter(
        [idx], [value],
        color=color,
        zorder=10,
    )

reve = compute_reve(sequence)
print("Sequence:", sequence)
print("Unique(X):", unique(sequence))
print("Order(Unique(X)):", pairwise_order(unique(sequence)))
print("Unique(Order(Unique(X))):", unique(pairwise_order(unique(sequence))))
print("Reve(X):", reve)

# Real plots, no label
ascending, descending = split_sequence(sequence)

for group in ascending:
    axis.plot(
        list(map(operator.itemgetter(0), group)),
        list(map(operator.itemgetter(1), group)),
        color="tab:blue"
)
for group in descending:
    axis.plot(
        list(map(operator.itemgetter(0), group)),
        list(map(operator.itemgetter(1), group)),
        color="tab:orange"
    )

yticks = []
yticklabels = []
osc = 0
for cross_target in range(1, len(sequence) + 1):
    begin = 0
    cross = 0
    for idx, (left, right) in enumerate(itertools.pairwise(sequence)):
        if left < cross_target < right or left > cross_target > right:
            cross += 1
    osc += cross

    yticks.append(cross_target)
    yticklabels.append(rf"$\mathit{{Cross}}(x_{{{cross_target}}})={cross}$")

for cross_target in range(1, len(sequence) + 1):
    if 6 < cross_target <= 6 + 5:
        axis_right.axhline(cross_target, color="lightcoral", ls="-.")
    else:
        axis_right.axhline(cross_target, color="lightgreen", ls="-.")

axis_right.set_yticks(yticks, labels=yticklabels)

axis.set_xlabel(rf"$\mathit{{Osc}}(X) = {osc}, \mathit{{Reve}}(X) = {reve}$")
pyplot.subplots_adjust(right=0.8)

pyplot.show()    
