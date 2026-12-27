---
layout: post
title: "Sorting strands patiently"
date: 2026-12-27
categories: presortedness
---

Like many a thing in this blog, today's article starts with a nap and the drowsy intuitions of a wandering mind.
Whatever link between concepts that originally led me there turned out to be incorrect,
yet it unlocked pretty much everything that's about to follow.

"What is it that led you there?" I can hear some whisper.
For the sake of keeping articles short and amenable enough, I'm not even going to sketch that idea today.

Instead, we are going to take a look back at an old quadratic sorting algorithm,
conceptually simple yet full of teachings.

## Strand sort

[Strand sort][strand-sort] is a list sorting algorithm that works as follows:
1. Initialize an empty output list.
2. Initialize a "strand" (another list) by moving the first element of the input list to it.
3. For each other element in the in the input list, if it is greater than the last element of the strand, move it there.
4. Merge the strand into the output list.
5. Repeat from step 2 until all elements of the input list have been moved to the output list.

![Animation of strand sort over a list of 5 elements, from Wikipedia](https://upload.wikimedia.org/wikipedia/commons/d/de/StrandSort.gif){:.centered_capped_size}

_Strand Sort Animation, from Wikipedia, the free encyclopedia_
{: style="color:gray; font-size: 80%; text-align: center;"}

A simpler description would be: strand sort extracts strands from the input list, and merges them one at a time in the output list.
Let's visualize those strands for good measure. Isn't it interesting how they never intersect?

![Plot showing the decomposition of a sequence of elements into strands]({{ site.baseurl }}/assets/images/TSB017/strands.png){:.centered}

While obviously quadratic, strand sort also exhibits some interesting adaptivity:
it performs $$O(\lvert X \rvert)$$ comparisons for an already sorted list,
and gracefully degrades to $$O(\lvert X \rvert^2)$$ for a list sorted in reverse order.
In fact, it's pretty obvious that the amount of work performed is directly related to the number of strands.

Regular readers of this blogs already know where I'm going with that, so let's get straight to the point:
_what if we used the number of strands in a sequence as a [measure of disorder][measures-of-disorder]?_

## Strands as a measure of disorder

Let's call $$\mathit{Strands}(X)$$ the measure of disorder that counts the number of strands into which a sequence $$\lvert X \rvert is decomposed by the process described in the previous section.

What do we know about it without in-depth analysis?
* It's $$1$$ when $$\lvert X \rvert$$ is already sorted[^1].
* It's $$\lvert X \rvert$$ when $$\lvert X \rvert$$ is sorted in reverse order.
* Generally speaking, it finds no sortedness in decreasing sequences.
* As such, it is clear that it cannot be symmetric over the input sequence.

A more interesting observation is that $$\mathit{Strands}$$ matches Chen & Carlsson's definition of a *partition* from *On Partitions and Presortedness of Sequences*:

> A *partition* on $$X$$ is a collection of pairwise disjoint non-empty subsets that together cover $$X$$.

Let's add to that the definition of $$\mathit{Spart}$$ from the same paper,
a generic measure of disorder which we already encountered [in a previous article][^2]:

> Let $$\mathit{Spart}(\mathcal{T}, X)$$ be the minimal size of a specific type $$\mathcal{T}$$ of partitions
> [into which a sequence $$X$$ of elements can be decomposed].
> It is easy to show that $$\mathit{Spart}(\mathcal{T}, X)$$ is a measure of presortedness [...].

And we get $$\mathit{Strands}(X) = \mathit{Spart}(\mathit{Strands}, X)$$.
That simple consideration allows us to make use of the following theorem:

> $$\Omega(\lvert X \rvert \log \mathit{Spart}(\mathcal{T}, X) + \lvert X \rvert)$$ comparisons are necessary for any $$\mathit{Spart}$$-optimal algorithm to sort $$X$$.

And that's enough to obtain a lower bound for any $$\mathit{Strand}$$-adaptive sorting algorithm:
it is $$\Omega(\lvert X \rvert \log \mathit{Strands}(X) + \lvert X \rvert)$$, and we cannot do better.

So. Can we devise such an algorithm?

## Strand sort in $$\Omega(\lvert X \rvert \log \mathit{Strands}(X) + \lvert X \rvert)$$ comparisons

A simple yet efficient implementation of strand sort would have the following outline:
1. Find all strands in a single pass.
2. Merge all strands with a [$$k$$-way merge algorithm][k-way-merge].

Any decent $$k$$-way merge runs in $$O(\lvert X \rvert \log k)$$ time, which would be $$O(\lvert X \rvert \log \mathit{Strands}(X))$$ in our case.
I'm not going to expand on that any further because it's a known and solved problem.

We that put aside, we can focus on the strands extraction step:
instead of extracting strands one by one with a wasteful $$O(n)$$ pass per strand, we want to extract all of them in a single pass.
A way to approach it is to observe that:
* The first element that does not belong to the first strand, belongs to the second.
* A subsequent element would face three scenarios:
  * If it's bigger than every element of the first strand, then it belongs to the first strand.
  * Otherwise, if it's bigger than every element of the second strand, then it belongs to the second strand.
  * Otherwise, it is the first element of the third strand.

![Illustration of the decision process described above]({{ site.baseurl }}/assets/images/TSB017/building-strands.png){:.centered}

We can generalize that logic into a complete strands gathering algorithm:
* Initialize an empty array of strands.
* For every element of the input sequence:
  * [Binary search][binary-search] the array of strands, comparing their biggest element.
  * If the new element is bigger than that of any strand, move it to the "oldest" such strand.
  * Otherwise, create a new strand and move the new element there.

![Show the decomposition of a sequence into strands]({{ site.baseurl }}/assets/images/TSB017/strands-decomposition.png){:.centered}
  
And that's it for strands gathering.
Each binary search takes at most $$O(\log \mathit{Strands}(X))$$ time, and the operation is repeated $$\lvert X \rvert$$ times,
leading to an overall complexity of $$O(\lvert X \rvert \log \mathit{Strands}(X))$$ for the strands extration step.
We got the algorithm we were looking for.

Feels familiar? That's because it's basically [patience sort][patience-sort] with [its comparator flipped][TSB004][^3].

## $$\mathit{Strands}$$ in the partial ordering

Now that we got a measure of disorder and a sorting algorithm that adapts to it,
it's natural to wonder where this new measure fits in the partial ordering of measures of disorder[^4].

![Conjectured complete partial ordering of measures of disorder]({{ site.baseurl }}/assets/images/TSB013/partial-ordering-conjecture.png){:.centered}

This time around, we are not going to compare $$\mathit{Strands}$$ to all measures in the grpah above.
There is actually a much simpler way to find where it fits.

The number of piles when patience sorting a sequence $$X$$ corresponds to the size of the [longest increasing subsequence][las] of $$X$$.
We use a patience sort with a *flipped* comparator,
so the number of strands logically corresponds to the size of the longest *decreasing* subsequence * $$X$$.
And *that* happens to match $$\mathit{SUS}(X)$$, the number of shuffled up-sequences that make up a sequence $$X$$.
That measure of presortedness was described as follows by Levcopoulos and Petersson in *Sorting Shuffled Monotone Sequences*:

> $$\mathit{SUS}$$ tells how many, not necessarily consecutive, upsequences have to be removed from a sequence in order to reduce it to the empty sequence.

So $$\mathit{Strands} = \mathit{SUS}$$, and the strands extraction process is an optimal way to decompose a sequence into a minimal number of increasing subsequences. Interestingly, *On Partitions and Presortedness of Sequences* also describes the exact same measure of presortedness under the name $$\mathit{Dec}$$.

## Conclusion

At the end of the day this post brings very little new information to the sorting table,
yet I was pleasantly surprised to discover how so many pieces of knowledge I had lying around fit so nicely together.
Looking back, it is funny how several papers about presortedness allude to flipped patience sort,
even describing how it works, without ever actually naming it.

The strand sort situation is arguably even weirder:
despite having a dedicated Wikipedia and being conceptually simple, I could barely find any public information regarding it.
It seems to have been invented in 1997 by Sergey Erokhin as a fallback for sorting small lists in a new [J Sort][j-sort] algorithm.
The only public source I could find that draws a link between patience sort and strand sort is the [Sorting Wiki][sorting-wiki],
which describes the latter as a "suboptimal/naive version of Patience Sort".

All in all, it feels like we all keep reinventing the same sorting-adjacent concepts,
giving them cute names, and somewhat failing to realize that they're basically more of just the same.
This article is my contribution to once again reinventing the wheel,
though I hope that it is sufficiently wheel-shaped this time to make it obvious how all spokes connect to the same hub.

## Notes

  [^1]: Having $$\mathit{Strands}(X) = 1$$ when $$X$$ is sorted means that it is not a measure of presortedness accordingly to Mannila,
        who requires that it equals $$0$$ in a such a scenario (axiom 1).
        However it satisfies Chen's definition which only requires that sorted sequences return a constant amount of disorder.

  [^2]: See [*Mono in the partial ordering of measures of disorder*][TSB013].

  [^3]: Some articles actually call this falvour of the algorithm *patience sort*,
        such as *Patience is a Virtue: Revisiting Merge and Sort on Modern Processors* by Chandramouli and Goldstein.
        That choice is made to make it adaptive to presorted runs, as we will see in the next section.
        However, the strict definition of patience sorting makes it look for *descending* strands.
        I use the strict definition of partience sorting due to its relationship to longest subsequences.

  [^4]: If you don't know about the partial ordering yet of measures of presortedness yet,
        see [previous][TSB008] [articles][TSB009] [about][TSB013] [that topic][TSB014]
        where I explain in depth what it means for a measure of disorder to be superior to another one.
        Those cover different techniques used to compare and rank such measures.


  [binary-search]: https://en.wikipedia.org/wiki/Binary_search
  [j-sort]: https://groups.google.com/g/fido7.ru.algorithms/c/dL4SAH96OPY/m/s4oABNtMCCYJ
  [k-way-merge]: https://en.wikipedia.org/wiki/K-way_merge_algorithm
  [las]: https://en.wikipedia.org/wiki/Longest_increasing_subsequence
  [measures-of-disorder]: https://github.com/Morwenn/cpp-sort/wiki/Measures-of-disorder
  [patience-sort]: https://en.wikipedia.org/wiki/Patience_sorting
  [sorting-wiki]: https://sortingalgos.miraheze.org/wiki/Sorting_algorithm
  [strand-sort]: https://en.wikipedia.org/wiki/Strand_sort
  [TSB004]: {% link _posts/2025-09-25-TSB004-std-flip.md %}
  [TSB008]: {% link _posts/2026-02-15-TSB008-amp-and-the-partial-ordering-of-measures-of-disorder-part-1.md %}
  [TSB009]: {% link _posts/2026-03-22-TSB009-amp-in-the-partial-ordering-of-measures-of-disorder-part-2.md %}
  [TSB013]: {% link _posts/2026-11-01-TSB013-mono-in-the-partial-ordering-of-measures-of-disorder.md %}
  [TSB014]: {% link _posts/2026-11-22-TSB014-relationships-between-osc-mono-and-reve.md %}
