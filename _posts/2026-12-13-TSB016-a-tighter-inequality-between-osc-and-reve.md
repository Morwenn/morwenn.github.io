---
layout: post
title: "A tighter inequality between Osc and Reve"
date: 2026-12-13
categories: presortedness
---

Another week, another article about comparing [measures of disorder][measures-of-disorder].
This blog post once agains builds upon all the previous articles from the same series,
so I invite new readers to refer to those for context:
* For $$\mathit{Runs}$$: [*Relationship between Amp and Runs*][TSB007].
* For $$\mathit{Mono}$$ and $$\mathit{Reve}$$: [*Relationship between Amp and Mono*][TSB012].
* For $$\mathit{Osc}$$: [*Relationships between Osc, Mono and Reve*][TSB014].

A few months ago, I mentioned that I frequently take short naps — almost every day lately —,
and that I'm often thinking of measures of disorder while diving through the initial stages of slumber.
I sometimes get interesting insights from the mutated perception of reality that results from that odd state of consciousness,
and analysing those occasinally gives me ideas for the blog.
In fact, that's how I originally came up with $$\mathit{Reve}$$ as a measure of disorder, and also where its name comes from[^1].

As such, it was only natural that I would be thinking of measures of disorder again while trying and failing to fall asleep during a 10h-long night bus trip.
The insights and structure of the article you're about to read pretty much all come from that long night,
though the exact mathematics were verified later with pen and paper, as well as with [RapidCheck][rapidcheck].

I hope that you will enjoy the trip more than I did mine!

## Pruning the extrema

Let's start by restating the inequality between $$\mathit{Osc}$$ and $$\mathit{Runs}$$ from a few weeks ago[^2]:

$$\mathit{Osc}(X) = \sum_{i=1}^{\lvert X \rvert} \lvert \mathit{Cross}(x_i) \rvert \le \sum_{i=1}^{\lvert X \rvert} 2 \cdot (\mathit{Runs}(X) + 1) - 2 = 2 \lvert X \rvert \cdot \mathit{Runs}(X)$$
 
Where:
* $$\lvert X \rvert$$ is the number of $$\mathit{Cross}(x_i)$$.
* $$\mathit{Runs}(X) + 1$$ is the number of runs in $$X$$[^3].
* $$2$$ is the maximal number of elements of a run that contribute to some $$\mathit{Cross}(x_i)$$.
* $$-1$$ accounts for the removal of one element of the run to which $$x_i$$ belongs,
  and another element for the last run of $$X$$, which can contribute at most $$1$$ element.

Over the last two articles, we focused on improving the part that's _inside_ the sum expression.
However, serial napping had already filled my head with other perspectives,
the first of which is a pretty trivial condiseration in retrospect:

What is the maximum number of elements in $$\mathit{Cross}(x_1)$$ and $$\mathit{Cross}(x_{\lvert X \rvert})$$?

![Plot showing that Cross at the extrema contribute no elements to Osc]({{ site.baseurl }}/assets/images/TSB016/pruning-the-extrema.png){:.centered}

You guessed it: zero, and also zero. Even when we allow duplicate elements in the sequence.

We can directly inject that result into the bounds of the sum, for any $$\lvert X \rvert \ge 2$$:

$$\mathit{Osc}(X) = \sum_{i=2}^{\lvert X \rvert - 1} \lvert \mathit{Cross}(x_i) \rvert \le \sum_{i=2}^{\lvert X \rvert - 1} 2 \cdot (\mathit{Runs}(X) + 1) - 2 = 2 \cdot (\lvert X \rvert - 2) \cdot \mathit{Runs}(X)$$

The same reasoning naturally applies to $$\mathit{Mono}$$ and $$\mathit{Reve}$$, which gives for $$\lvert X \rvert \ge 2$$:

$$\mathit{Osc}(X) \le (\lvert X \rvert - 2) \cdot \mathit{Reve}(X) \le 2 \cdot (\lvert X \rvert - 2) \cdot \mathit{Mono}(X) \le 2 \cdot (\lvert X \rvert - 2) \cdot \mathit{Runs}(X)$$

## Creeping from the edges

Now, assuming all elements of $$X$$ are distinct[^4]: what is the maximum possible number of elements in $$\mathit{Cross}(x_2)$$?
What about $$\mathit{Cross}(x_3)$$?

![Plot showing each individual Cross for a sequence of elements that maximizes Osc: 6, 8, 4, 10, 2, 12, 1, 11, 3, 9, 5, 7]({{ site.baseurl }}/assets/images/TSB016/osc-max.png){:.centered}

The image above pictures a strongly oscillating sequence for which $$\mathit{Osc}$$ is maximal[^5].
We can see that $$\lvert \mathit{Cross}(x_2) \vert = 2$$ and $$\lvert \mathit{Cross}(x_3) \vert = 4$$.
Extending the logic further up the figure, we can easily conclude that $$\lvert \mathit{Cross}(x_n) \vert = 2(n-1)$$.

The same logic holds if we start from the top of the diagram, and both meet in the middle, where $$\mathit{Cross}(x_i)$$ is maximal.
We can obtain an upper bound on $$\mathit{Osc}$$ by summing all $$\mathit{Cross}(x_i)$$ from the top part,*
and all of those from the bottom part — which happen to be equal when $$X$$ has an even number of elements:

$$
\begin{aligned}
\mathit{Osc}(X) & \le 2 \cdot \sum_{k=1}^{\frac{\lvert X \rvert}{2} - 1} 2k\\
                & = 2 \cdot (\frac{\lvert X \rvert}{2} - 1 + 1)(\frac{\lvert X \rvert}{2} - 1)\\
                & = \lvert X \rvert \cdot (\frac{\lvert X \rvert}{2} - 1)\\
                & = \frac{\lvert X \rvert^2}{2} - \lvert X \rvert\\
                & = \frac{\lvert X \rvert^2 - 2 \lvert X \rvert}{2}\\
                & = \frac{\lvert X \rvert(\lvert X \rvert - 2)}{2}
\end{aligned}
$$

And that bound matches the one given in *Adaptive Heapsort* by Levcopoulos and Petersson for sequences with an even number of elements.
For an odd number of elements, the aforementioned paper gives a slightly tighter inequality:

$$\mathit{Osc}(X) \le \frac{\lvert X \rvert(\lvert X \rvert - 2) - 1}{2}$$

## A maximal bound that depends on $$\mathit{Reve}$$

The maximal case of $$\mathit{Osc}$$ described in the previous section is also maximal for $$\mathit{Reve}$$,
which isn't all that surprising considering that $$\mathit{Reve}$$ is also fundamentally a measure of oscillation.
That led me to question whether it was possible to derive a new bound between both from there.

I asked myself: how can we insert elements in the previous scenario in a way that maximizes $$\mathit{Osc}$$ without changing $$\mathit{Reve}$$?
The easy answer is to insert them all in the "middle" of the plot (vertically),
such that they contribute to the run-like structures that define $$\mathit{Reve}$$ without creating new oscillations.
That makes every new element cross the highest possible number of existing oscillations.

![Same figure as the previous one, with elements inserted in the middle in a way that doesn't make Reve increase: 6, 13, 8, 4, 15, 10, 2, 17, 11, 1, 16, 7, 3, 14, 9, 5, 12]({{ site.baseurl }}/assets/images/TSB016/max-osc-for-reve.png){:.centered}

The figure above looks more or less like a vertically stretched rendering of the previous one.
As we can see, the result of $$\mathit{Osc}$$ in this new figure corresponds to the previously computed maximum,
to which we add $$\mathit{Reve}(X)$$ for each newly inserted element.

The number of such newly inserted elements is $$\lvert X \rvert - \mathit{Reve}(X) - 2$$,
and the number of other elements in the sequence is logically $$\mathit{Reve}(X) + 2$$.
Now that all parts of the sum are a function of $$\mathit{Reve}(X)$$,
we can derive a maximum bound for $$\mathit{Osc}(X)$$ in terms of $$\mathit{Reve}(X)$$ when the latter is even:

$$
\begin{aligned}
\mathit{Osc}(X) & \le \frac{(\mathit{Reve}(X) + 2)(\mathit{Reve}(X) + 2 - 2)}{2} + \mathit{Reve}(X) \cdot (\lvert X \rvert - \mathit{Reve}(X) - 2)\\
                & = \mathit{Reve}(X) \cdot (\frac{\mathit{Reve}(X) + 2}{2} + \lvert X \rvert - \mathit{Reve}(X) - 2)\\
                & = \mathit{Reve}(X) \cdot (\frac{\mathit{Reve}(X)}{2} + 1 + \lvert X \rvert - \mathit{Reve}(X) - 2)\\
                & = \mathit{Reve}(X) \cdot (\lvert X \rvert - \frac{\mathit{Reve}(X)}{2} - 1)
\end{aligned}
$$

A similar development when $$\mathit{Reve}(X)$$ is odd gives $$\mathit{Osc}(X) \le \mathit{Reve}(X) \cdot (\lvert X \rvert - \frac{\mathit{Reve}(X)}{2} - 1) - \frac{1}{2}$$.

## Conclusion

The bound we obtained is much more satisfying that what we had so far,
being a smooth curve that hugs tightly the upper bound of $$\mathit{Osc}$$ when $$\mathit{Reve}$$ is maximal.

![Plot showing the three bounds mentioned in this article with Reve as the abscissa, and the maximum value of Osc as the ordinate]({{ site.baseurl }}/assets/images/TSB016/osc-vs-reve.png){:.centered}

I hoped that I could use it to derive better bounds for $$\mathit{Runs}$$ and $$\mathit{Mono}$$ too,
but it turns out I can't just substitute them in the inequality.
Better bounds for those will have to wait for another time.

## Notes

  [^1]: $$\mathit{Reve}$$ stands for "reversals" (of the direction into which the elements of a sequence grow),
        but also corresponds to the French word _rêve_, which translates to _dream_.

  [^2]: See [*Relationships between Osc, Mono and Reve*][TSB014].

  [^3]: $$\mathit{Runs}(X)$$ counts the number of runs in $$X$$, minus $$1$$, to respect Mannila's axioms for measures of presortedness.
        See [*Relationship between Amp and Runs*][TSB007] for more information.

  [^4]: Having duplicate elements in the sequence only makes the value of $$\mathit{Osc}$$ smaller,
        so it makes sense to focus on a scenario where all elements are distinct when we wish to find an upper bound.

  [^5]: The construction of such a sequence for which $$\mathit{Osc}$$ is maximal is described by Levcopoulos and Petersson in *Adaptive Heapsort*.


  [measures-of-disorder]: https://github.com/Morwenn/cpp-sort/wiki/Measures-of-disorder
  [rapidcheck]: https://github.com/emil-e/rapidcheck
  [TSB007]: {% link _posts/2025-11-09-TSB007-relationship-between-amp-and-runs.md %}
  [TSB012]: {% link _posts/2026-07-26-TSB012-relationship-between-amp-and-mono.md %}
  [TSB014]: {% link _posts/2026-11-22-TSB014-relationships-between-osc-mono-and-reve.md %}
