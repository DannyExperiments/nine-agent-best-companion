# Q3472: The smallest unstable best-companion instance has nine agents

**Exact question.** Michael McKay, *Algorithmic Aspects of Fixed-Size Coalition Formation*, University of Glasgow PhD thesis, [§4.5, printed p. 53](https://theses.gla.ac.uk/83367/3/2023McKayPhD.pdf), asks for the minimum size of an instance of 3DR-B with no stable matching. The paragraph reports the bounds 9 and 15, followed by:

> but the precise number of agents remains open.

The [official thesis record](https://theses.gla.ac.uk/83367/) is the latest primary version located for the question. We establish that the minimum is **9**. Each agent strictly ranks all others, compares triples solely by their best companion, and requires a strict improvement in that best rank to join a blocking triple. Matchings are partitions into triples.

## Nine agents: exact finite witness

The following rows are best to worst, with agents numbered from 0 to 8.

| Agent | Preferences |
|---|---|
| 0 | 7 5 2 8 1 3 4 6 |
| 1 | 4 8 0 3 6 7 5 2 |
| 2 | 8 7 1 0 4 5 6 3 |
| 3 | 7 2 5 0 4 6 8 1 |
| 4 | 8 0 1 5 2 6 7 3 |
| 5 | 2 1 4 0 7 3 8 6 |
| 6 | 5 0 1 4 8 3 7 2 |
| 7 | 1 4 2 0 5 6 8 3 |
| 8 | 0 7 5 2 6 4 3 1 |

To verify the witness, take the least remaining agent and try every pair of partners, then repeat on the remaining six and three. Each partition is listed exactly once, since at each step its triple containing the least agent determines the pair uniquely. There are 28 × 10 = 280. Given a partition M, let r_i(M) be the smaller of the positions of the two companions of i in its row. For each candidate triple ijk, its coverage consists of exactly the partitions for which, for each of i,j,k, at least one of the other two agents comes strictly before position r_i(M), r_j(M), or r_k(M), respectively. The following is an explicit covering certificate. Each entry shows the new number of partitions covered by that triple, excluding those covered by earlier triples, using the rank test just specified:

```
147:76  078:39  238:27  048:18  178:16  145:15
047:14  017:13  478:11  256: 8  012: 6  015: 6
158: 5  058: 4  237: 4  018: 3  128: 3  146: 3
458: 3  024: 2  045: 1  248: 1  258: 1  278: 1
```

These counts sum to 280. The included Python verifier computes the counts by the rank test and independently checks the union over all 84 triples. The search routine is provenance only; verifying the displayed instance does not require it.

## No smaller instance

McKay already proved this direction in Theorem 4.4. Here is also a direct proof. Three agents have just one triple. On six agents draw a directed arc from each agent to its overall first choice. It suffices either to put a triple closed under first choices together (the only three agents who could then block form the other assigned triple), or to satisfy first choices for at least four agents, so that at most two agents could strictly improve.

There is at least one directed cycle, and none of length one. A 3-cycle gives a closed triple. A 6-cycle split into two paths of three vertices retains four arcs inside triples. For a 5-cycle, put the remaining agent in a triple with its first choice on the cycle and one cycle neighbor of that choice, leaving three consecutive vertices. The two triples retain at least two arcs each.

For a 4-cycle, if the two outside agents form a 2-cycle, use three consecutive cycle vertices in one triple and the outside pair with the last cycle vertex in the other. If one outside agent points to the other who points to the 4-cycle, put this directed length-two path together and use the other three cycle vertices as the second triple. The remaining case is that both outside agents point directly to the cycle. If their targets coincide, put them with the common target. Otherwise split the cycle into two consecutive pairs with the two targets in different pairs. Such a split exists: the two possible consecutive-pair decompositions never pair the same two cycle vertices. Add each outside agent to the pair containing its target. Again at least four arcs are retained. Finally, if every cycle is a 2-cycle, either an outside vertex points to a cycle (giving a closed triple), or every vertex lies on a 2-cycle (in which case we can keep two of these pairs intact). This exhausts all cases. Consequently every smaller permissible population has a stable matching.

## Literature boundary

The thesis's 15-agent upper bound uses three cyclic five-agent gadgets, not this nine-agent instance. Its lower bound is explicitly reused and separately checked. We checked the official source and author's related publication listings and searched for later best-companion/3DR-B constructions at sizes 9 and 12, including under the exact thesis title and the name of its pentagadget. No matching result or easy implication was located. The same author's results for additively separable triples, the worst-companion rule, cyclic 3-partite preferences, and ordinary two-person roommates do not settle this question. Priority is not certified.
