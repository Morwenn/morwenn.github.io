import enum
import itertools
import numpy
import operator
from matplotlib import pyplot

fig, axis = pyplot.subplots()
axis_right = axis.twinx()

sequence = [6, 8, 4, 10, 2, 12, 1, 11, 3, 9, 5, 7]

axis.plot(sequence, color="tab:blue")
axis.scatter(list(range(len(sequence))), sequence, color="tab:blue")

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

    axis_right.axhline(cross_target, color="lightgreen", ls="-.")
    yticks.append(cross_target)
    yticklabels.append(rf"$\mathit{{Cross}}(x_{{{cross_target}}})={cross}$")

axis_right.set_yticks(yticks, labels=yticklabels)

axis.set_xlabel(rf"$\mathit{{Osc}}(X) = {osc}$")
pyplot.subplots_adjust(top=0.95, right=0.8)

pyplot.show()    
