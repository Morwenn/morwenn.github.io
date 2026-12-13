import numpy
from matplotlib import pyplot

def compute_osc_6(reve_x, n):
    res = []
    for value in reve_x:
        if value % 2 == 0:
            res.append(value * (n - value//2 - 1))
        else:
            res.append((value * (2*n - value - 2) - 1)//2)
    return numpy.asarray(res)

n = 100
reve_x = numpy.array(range(n - 1))
osc_1 = n * reve_x
osc_2 = (n - 2) * reve_x
osc_3 = compute_osc_6(reve_x, n)

for sequence, label, color in [
    (osc_1, r"$\mathit{Reve}(X) \cdot |X|$", "tab:blue"),
    (osc_2, r"$\mathit{Reve}(X) \cdot (|X| - 2)$", "tab:orange"),
    (osc_3, r"$\mathit{Reve}(X) \cdot (|X| - \frac{\mathit{Reve}(X)}{2} - 1)$", "tab:green"),
]:
    pyplot.plot(sequence, color=color, label=label)

max_osc = n * (n - 2) / 2
pyplot.axhline(max_osc, color="lightcoral", ls="-.", label=r"$\frac{|X| (|X| - 2)}{2}$")

pyplot.xlabel(f"Reve(X)")
pyplot.ylabel(f"Maximum Osc(X)")

pyplot.legend()
pyplot.show()    
