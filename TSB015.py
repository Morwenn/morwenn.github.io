import numpy
from matplotlib import pyplot

n = 40
runs_x = numpy.array(range(n))
osc_1 = 2 * n * runs_x + n
osc_2 = 2 * n * runs_x
osc_4 = n * (runs_x + n//2)
osc_5 = numpy.asarray([n * (n - 1)] * n)

for sequence, label, color in [
    (osc_1, r"$2 |X| \cdot \mathit{Runs}(X) + |X|$", "tab:blue"),
    (osc_2, r"$2 |X| \cdot \mathit{Runs}(X)$", "tab:orange"),
]:
    pyplot.plot(sequence, color=color, label=label)

for sequence, label, color in [
    (osc_4, r"$|X|(\mathit{Runs}(X)+1+\frac{|X|}{2})$", "tab:green"),
    (osc_5, r"$|X|(|X|-1)$", "tab:purple"),
]:
    pyplot.plot(numpy.arange(n//2, n), sequence[n//2:], color=color, label=label)

max_osc = n * (n - 2) / 2
pyplot.axhline(max_osc, color="lightcoral", ls="-.", label=r"$\frac{|X| (|X| - 2)}{2}$")

pyplot.xlabel(f"Runs(X)")
pyplot.ylabel(f"Maximum Osc(X)")

pyplot.legend()
pyplot.show()    
