# Programming workshops · OCR H446/02

Start with the [foundation exercises](../../Topic%20practice/computer-science/01.md). These original practice problems cover OCR H446 sections 2.1–2.3. Python 3 is illustrative. C# remains provisional until college confirms the language. Keep all practice separate from assessed work.

**First sitting** — do workshop 1 up to the first test. For each workshop, trace the example on paper, cover it and try the numbered check on fresh paper. Then implement one routine at a time. Explain why it works before moving on. Both exams are written.

## Set up once

Open this folder in an editor and open its terminal here. A terminal lets you type commands. On macOS run these lines in order. The copy command leaves existing work intact.

```sh
python3 --version
cp -n starter.py practice.py
python3 -B check.py Basics.test_count
```

You need Python 3, with no extra packages. On Windows copy starter.py to practice.py in Explorer once and use `py -3` in place of `python3`. Edit only practice.py. The first run should report `NotImplementedError` for an untouched exercise. Replace that line under the named definition, save, then repeat the test. A failure shows the actual and expected values for an assertion. For an error read the last line first, then find the relevant line in practice.py.

Use `python3 -B check.py Search` for a group, or omit the group for all tests. Groups are Basics, Search, Sort, Structures and Paths. A pass checks examples only. Show the requested method by hand too. Avoid built-in searching and sorting shortcuts. Use small inputs so recursive calls fit in memory.

## 1 · Which journeys fit? (2.1.1–5, 2.2.1)

A journey board must count open journeys within a minute limit. **Abstraction** keeps only relevant details. Represent each journey by an integer duration, negative if closed. Ignore bus colour. This loses departure times, so the model cannot tell whether you can catch a bus. Inputs are a list and a non-negative integer limit. Output is a count. A **precondition** is something required before starting, here that all durations use the same units and closure rule.

**Decompose** the work into reading, validating, counting and displaying. Count only after validation. A reusable counting function can serve a phone and a station display. A **cache** saves a previous result for a repeated request. Key it by timetable version and limit, including live closures in the version. This saves repeat scans but uses memory and needs updating.

Two depots can fetch their lists concurrently (work overlaps in time). While one waits for a reply the other can progress. Combine their disjoint lists only when both arrive. If both instead update one total they might read 3 and each write 4, losing one increment. Separate counts followed by one addition avoid that race.

**Trace** this OCR-style pseudocode. Index 0 means the first position. AND requires both comparisons to be true. A for loop includes its final index.

```text
array t[4]
t[0] = -1
t[1] = 0
t[2] = 6
t[3] = 5
count = 0
for i = 0 to 3
    if t[i] >= 0 AND t[i] <= 5 then
        count = count + 1
    endif
next i
print(count)
```

| i | duration | branch taken? | count afterwards |
|---|---:|---|---:|
| 0 | −1 | no | 0 |
| 1 | 0 | yes | 1 |
| 2 | 6 | no | 1 |
| 3 | 5 | yes | 2 |

**Python bridge.** A function names reusable steps. The parameters in brackets receive inputs. Indent each nested block four more spaces after its colon. Triple quotes in the starter describe the task. This example totals distances.

```python
def distance(parts):
    total = 0
    for part in parts:
        if part > 0:
            total = total + part
    return total

print(distance([3, -1, 2]))
```

The loop visits each value. The total goes 0 → 3 → 3 → 5. Return sends 5 to the caller, which prints it. For **count_open**, change the decision and the amount added. Python uses lowercase `and`. Return after the loop so even an empty list gets a result. Run Basics.test_count.

**Debugging lab.** In an IDE (editor with integrated development tools), temporarily change the upper comparison to strict less than. Run the test. Set a breakpoint on the condition, start check.py in debug mode and watch the time and count. Step over one instruction at a time. Compare the first time equal to the limit with your paper trace. Fix the comparison and rerun. Stepping into a call shows its local variables. The call stack lists unfinished calls.

**Check 1.** Trace [4, −2, 5, 0] with limit 4. Design pseudocode to return the first qualifying index or −1. Show an input that would expose a premature return. If the question changes to “arrive before noon”, what extra input and cache change are needed?

## 2 · Who owns the value? (2.2.1)

A procedure performs an action. A function supplies a result. Splitting work into these modules lets you test each independently. A local variable belongs to one call. A global is accessible across routines and can remain allocated throughout the run. Sharing one setting is convenient, but any writer can unexpectedly affect other calls. Passing a setting explicitly makes dependencies visible.

```text
global fee = 2
procedure charge(x:byVal, y:byRef)
    x = x + fee
    y = y + x
endprocedure
a = 3
b = 4
charge(a, b)
print(a)
print(b)
```

By value supplies a copy of the integer, protecting a from reassignment. By reference gives access to the caller's variable, useful for updating it but risking unintended changes. On entry x is 3 and y refers to b. Now x becomes 5, then b becomes 9. Outputs are 3 and 9. Python binds local names to objects. Reassigning a parameter does not reassign the caller's variable, though changing a shared list changes what the caller sees.

**Recursion** means a routine calls itself. Each call stores its own parameters and where to resume. A base case answers directly. Each other call must move closer to it.

```text
function twice(n)
    if n == 0 then
        return 0
    endif
    return 2 + twice(n-1)
endfunction
```

For 2, pause with 2 + twice(1), then 2 + twice(0). Return 0, then 2, then 4. In **steps** add the current n instead of 2. A loop adding 1 through n also takes linear time but needs only a fixed number of variables. Recursion mirrors the definition and uses one stack frame per unfinished call.

**Objects.** A class is a template. Calling `Pass(2)` creates an instance. Its constructor stores 2 in an attribute, `self._fee`. A method is a routine on an object. Grouping data and operations and using methods to control access is encapsulation. The underscore signals internal use by convention. `Pass(2).cost(5)` gives 7. ReturnPass inherits the constructor and overrides cost. Use `super().cost(...)` to call the parent method with an adjusted duration. The same call can behave differently depending on object type (polymorphism). Try Basics.test_steps and Basics.test_pass.

**Check 2.** Swap byVal and byRef in charge and trace again from scratch. Rewrite the original using a fee parameter. Trace steps(4) on return. Predict the costs for Pass(4) and ReturnPass(4) at 3 minutes.

## 3 · Pack a box (2.2.2)

“Best box” is vague. “Choose items totalling exactly 5 kg, each at most once” has measurable inputs, a testable result and finitely many choices. Recognise this as subset selection. Abstract away colour, keeping weights. For **pick**, try items in input order. At each position take it first, then skip it if that branch fails. **Backtracking** means returning to an earlier choice and trying an alternative.

With [4, 3, 2] and 5, take 4 leaving 1. Taking 3 overshoots. Skip 3 and taking 2 also overshoots. Skipping both leaves 1 with nothing left. Undo 4. Take 3 then 2, leaving 0. Return [3, 2]. Positive weights make it safe to abandon a negative remainder. Zero remaining means success even at the end. Use [] for that success and None for failure. Test with `is not None` because an empty list also counts as false. Move the index forward on both branches. Run Basics.test_pick.

Other tools for the packing line:

- **Data mining** looks for patterns in many records. Compare damage rates by box type, then check on fresh data. Heavy contents might explain a difference.
- A **heuristic** is a practical guide, such as taking the heaviest item that fits. It can miss the solution above.
- **Performance modelling** estimates throughput before buying equipment. Packing takes 3 minutes and labelling takes 2. One worker doing both needs 10 minutes for two boxes.
- **Pipelining** overlaps stages on different boxes. With separate workers, box one packs during minutes 0–3 and labels during 3–5. Box two packs during 3–6 and labels during 6–8. Packing limits steady output to one every 3 minutes.
- **Visualisation** can reveal a bottleneck. Draw a horizontal time bar per worker and shade busy intervals. The gaps on the labelling row show spare time.

**Check 3.** Trace pick([5, 4, 3], 7). Give the finish times for three boxes with the same two workers, then with labelling slowed to 4 minutes. Assume immediate handover, room to wait and no setup delay.

## 4 · Search a list (2.3.1a–d, f)

A list holds values in order. In Python `len(a)` gives the number of items, `range(len(a))` gives indices from 0 up to but excluding that number. **linear** checks each in turn. In [8, 2, 8], finding 2 takes two probes and returns 1. Only return −1 after exhausting the list.

For **binary** use distinct ascending values. Each comparison rules out a whole side because everything on that side is ordered. Trace with a = [2, 4, 7, 9, 12], n = 5 and key = 9. DIV discards the fractional part here (Python //).

```text
function find(a, n, key)
    low = 0
    high = n - 1
    while low <= high
        mid = (low + high) DIV 2
        if a[mid] == key then
            return mid
        elseif a[mid] < key then
            low = mid + 1
        else
            high = mid - 1
        endif
    endwhile
    return -1
endfunction
```

| low | high | mid | value | next action |
|---:|---:|---:|---:|---|
| 0 | 4 | 2 | 7 | low becomes 3 |
| 3 | 4 | 3 | 9 | return 3 |

Moving beyond mid guarantees progress. Python uses `elif` and indentation instead of end markers. Run Search.

**Check 4.** Repeat for 8. Why would the same method miss 2 in [2, 1, 3]? Choose a search for a single query on an unsorted delivery list and for thousands on a fixed sorted list.

## 5 · Put records in order (2.3.1f)

Use [4, 1, 3, 2] each time. Cover the next step and predict it. Implement the four Sort tasks without library sorts.

- **bubble** compares neighbours from left to right. Swap 4 with 1, then 3, then 2 → [1, 3, 2, 4]. The last place is fixed. Next pass gives [1, 2, 3, 4]. Stop after a pass without swaps or when one place remains. In Python swap with `a[i], a[j] = a[j], a[i]`.
- **insertion** grows a sorted beginning. Save 1, shift 4 right, place 1 → [1, 4, 3, 2]. Insert 3 → [1, 3, 4, 2]. Insert 2 by shifting 4 and 3 → [1, 2, 3, 4]. Check the left boundary before reading a previous position. Both routines change the original list and return None.
- **merge_sort** uses divide and conquer. Split into smaller versions of the same problem, solve each, combine. Split [4, 1] and [3, 2] again into singles. Merge pairs into [1, 4] and [2, 3]. Compare the two front values, taking the smaller each time (left on equality). Take 1, 2, 3 and copy the remaining 4. Track two indices. Python `a[:m]` stops before m and `a[m:]` starts there.
- **quick** chooses the first value as pivot. Group all items into smaller [1, 3, 2], equal [4], larger []. Repeat on the outer groups only. Pivot 1 leaves [3, 2] above it. Pivot 3 puts 2 below it. Join with list addition to get [1, 2, 3, 4]. Both recursive sorts return fresh lists. Copy zero or one items with `a[:]`. Append a single item to a list with `items.append(x)`.

**Check 5.** On [3, 1, 3, 2] give the first bubble pass, first insertion, two sorted halves for merge and first quick partition. Why keep all equal values together?

## 6 · How much work? (2.3.1a–d)

Let n count inputs. Count operations and peak extra memory separately. Big O describes an asymptotic upper bound as input grows. Use close bounds here. Drop constants and lower terms, so 3n² + 4n becomes O(n²). Two successive full scans add, while scanning all n items for each of n rows multiplies. Best and worst refer to easiest and hardest inputs of size n. An average needs assumptions about which inputs occur.

Sketch these operation counts for n = 1, 2, 4, 8. Horizontal axis is n. Vertical axis is work. Halving 8 → 4 → 2 → 1 takes three steps, so log₂ 8 = 3.

| Growth | Example | Counts |
|---|---|---|
| constant | index one slot | 1, 1, 1, 1 |
| logarithmic | successive exact halvings | 0, 1, 2, 3 |
| linear | visit each item | 1, 2, 4, 8 |
| linearithmic | n items per level for log₂ n levels | 0, 2, 8, 24 |
| quadratic (polynomial) | all ordered pairs | 1, 4, 16, 64 |
| exponential | take or skip each item, counting complete choices | 2, 4, 16, 256 |

For the implementations here, assuming constant-cost comparisons and indexing:

| Algorithm | Best time | Worst time | Worst extra space |
|---|---|---|---|
| linear | O(1) | O(n) | O(1) |
| iterative binary | O(1) | O(log n) | O(1) |
| early-stop bubble, insertion | O(n) | O(n²) | O(1) |
| merge | O(n log n) | O(n log n) | O(n) |
| three-group quick | O(n) all equal | O(n²) | O(n²) |

With distinct keys, balanced quick partitions give O(n log n), also expected for random permutations. First pivot on sorted distinct data keeps lists of length n, n−1 and so on alive down the recursive calls. In-place variants have different space costs. Merge does a linear amount per level regardless of order. Insertion can save work on nearly sorted lists.

**Check 6.** For 15 distinct sorted keys, how many midpoint probes at worst? How many probes on average for a successful linear search with each position equally likely? Choose a sort for a large random list needing predictable worst-case time if spare memory is available. Justify.

## 7 · Store and retrieve (2.3.1e)

**Stack** means last in first out, like undo. Push 6 then 9 and pop gives 9. **Queue** means first in first out, like print jobs. Enqueue 6 then 9 and dequeue gives 6. Their logical sizes change. Buffer uses a fixed array for either, rejecting overflow and returning None on underflow.

For capacity 3 fill [6, 9, 2]. Removing oldest leaves [None, 9, 2], front 1, size 2. The next free slot is (front + size) MOD capacity = 0. MOD means remainder, written % in Python. Add 8 there. Newest is one position before the next free slot, wrapping around. Run Structures.test_buffer.

**Linked list.** Each Link stores data and a reference to the next Link. The head points at the first. None ends the chain. Prepend 6 to 9 → 2 by making a Link(6, head) and using it as the new head. Locate by following one reference at a time. To delete 9, redirect 6's following reference to 2. To delete 6 return its successor as head. Use `is None` before reading attributes. Run Structures.test_links.

**Tree.** A root has children, each the root of a smaller tree. A leaf has none. Folders may have many children stored as a linked list. A binary tree has at most two. In a binary search tree smaller keys go left and larger right. Ignore duplicates here. Insert 6, 3, 8, 7 by following comparisons to a vacant link.

```text
     6
    / \
   3   8
      /
     7
```

Post-order visits left subtree, right subtree, then root. This lets you delete children before parents. Breadth-first uses a queue to visit shallow levels first. Here is a procedure using null for a missing node.

```text
procedure show(node)
    if node != null then
        show(node.left)
        show(node.right)
        print(node.value)
    endif
endprocedure
```

At 6 pause to visit 3. Both missing children return immediately so print 3. Visit 8, which must print 7 first. Finish 8 then 6. For breadth-first, start with [6]. After each visit the queue becomes [3, 8], [8], [7], []. In Python use `deque()`, append and popleft. Return lists of visits for both tasks.

Delete a leaf by replacing it with None. Replace a one-child node with its child. For two children copy the smallest value from the right subtree, then remove that occurrence there. Deleting 6 makes 7 the root with children 3 and 8. Assign the returned subtree back to its parent link, including the top-level root. Run Structures.test_tree.

**Check 7.** At capacity 3 add 1, 2, 3, take oldest, add 4, take newest. Give removals, front and remaining logical order. Delete the first 4 from 4 → 2 → 4. Build the search tree for 5, 8, 2, 4, 6. Give both traversal orders and redraw after deleting 5.

## 8 · Cheapest route (2.3.1f)

A graph has vertices (places) and edges (connections). Here edges are directed with non-negative costs. A Python dictionary maps keys to values. Write one entry per vertex, even a dead end. For example:

```python
graph = {"S":{"A":2, "B":1}, "A":{"G":2}, "B":{"G":6}, "G":{}}
h = {"S":4, "A":2, "B":6, "G":0}
```

Keep the best known cost g from S (initially 0 for S, infinity elsewhere). Waiting vertices have been discovered but have no final cost yet. **Dijkstra** settles the waiting vertex with smallest g. **A-star (A*)** uses smallest g + h where h estimates cost still to go. Break equal priorities alphabetically. Use a consistent estimate here, zero at G and satisfying h(u) ≤ edge cost + h(v) for each edge u → v. Thus moving along an edge cannot lower the estimated total along that path. All-zero h gives Dijkstra.

Start with just S waiting. Record each settled name including the goal. Stop when the goal is settled. Otherwise try each outgoing edge, replacing a neighbour's cost and predecessor only if cheaper and putting that neighbour in waiting. This improvement is called relaxation. Exhausted waiting means unreachable. Return the pair (goal cost or None, settled list). Predecessors are for the paper trace only. In Python iterate with `for v, weight in graph[u].items():`. A set holds unique names. Use `waiting = {start}`, add and remove. To choose the minimum compare pairs (priority, name) in that order.

| Dijkstra settles | waiting afterwards, shown with g | predecessor of G |
|---|---|---|
| S | A 2, B 1 | unknown |
| B | A 2, G 7 | B |
| A | G 4 | A |
| G | empty | A |

Follow G back to A then S and reverse to get S → A → G. Settled order includes B even though the route skips it. With the displayed h, A has priority 4 and B has 7. After A, G has 4 so settle G before B. Same cost, fewer visits.

For **estimate**, on a grid with unit horizontal and vertical moves, add absolute coordinate gaps using `abs`. From (1, 2) to (4, 0) this gives 3 + 2 = 5. One step reduces the estimate by at most one. Obstacles may lengthen the real route. Run Paths.

**Check 8.** Use S → A 1, S → B 3, A → G 6, B → G 1 and no other edges. Trace both methods with zero estimates for Dijkstra and h(S,A,B,G) = (4,6,1,0) for A*. Give settlement orders, final route and cost. Why avoid stopping when G is first discovered?

## After the checks

Compare your reasoning with the [written answers](solutions/answers.md), then inspect [one implementation](solutions/practice.py) only after your own attempt. Explain a difference, close the answer and try a changed input tomorrow. To test the reference code separately run `python3 -B check.py --solutions`.
