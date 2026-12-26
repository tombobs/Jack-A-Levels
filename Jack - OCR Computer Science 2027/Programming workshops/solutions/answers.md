# Written checks · worked answers

1. Counts after each visit are 1, 1, 1, 2. For [−1, 3] and limit 4 the correct index is 1. Returning −1 on the first failure would miss it. Add departure times and use departure plus duration strictly before noon on the intended day. Include date, departures and cutoff in the cache key or version.

   ```text
   function first(t, n, limit)
       i = 0
       while i < n
           if t[i] >= 0 AND t[i] <= limit then
               return i
           endif
           i = i + 1
       endwhile
       return -1
   endfunction
   ```

2. With modes swapped, x changes a to 5. Local y reaches 9 but b stays 4. For the original behaviour remove the global and call the following with charge(a, b, 2). The recursive returns for n from 0 to 4 are 0, 1, 3, 6, 10. Costs are 3 + 4 = 7 and 2 × 3 + 4 = 10.

   ```text
   procedure charge(x:byVal, y:byRef, fee:byVal)
       x = x + fee
       y = y + x
   endprocedure
   ```

3. Taking 5 leaves 2. Trying 4 leaves −2. Skipping 4 and trying 3 leaves −1. Skipping both runs out with 2 still needed. Skip 5, take 4 then 3, leaving 0. Return [4, 3]. Packing finishes at 3, 6, 9. Labels finish at 5, 8, 11. With four-minute labels, start each at the later of pack completion and previous label completion, giving starts 3, 7, 11 and finishes 7, 11, 15.

4. (low, high, mid, value) goes (0,4,2,7), (3,4,3,9). Now low 3 exceeds high 2 so return −1. The unsorted example tests 1, discards the left side containing 2, then tests 3 and fails. Scan once to avoid sorting overhead for one unsorted query. Repeatedly halve the fixed sorted list for logarithmic work per query.

5. Bubble gives [1, 3, 2, 3]. Insertion gives [1, 3, 3, 2]. Merge combines [1, 3] and [2, 3]. Quick groups [1, 2], [3, 3], []. Both copies survive and neither needs another recursive call. Sending all equal values including the pivot back into one recursive call could repeat forever.

6. At most four probes (15 → 7 → 3 → 1 candidates before probes). Mean linear probes are (1 + … + 15) / 15 = 8. Merge has logarithmically many levels of linear work, O(n log n) even in the worst case, with O(n) extra space. First-pivot quick can repeatedly split off just one item.

7. Remove 1 then 4. Front is index 1. Logical order is [2, 3]. The new linked head is 2 followed by the last 4. Root 5 has left child 2 with right child 4 and right child 8 with left child 6. Post-order is 4, 2, 6, 8, 5. Breadth-first is 5, 2, 8, 4, 6. Move the successor 6 up and remove its old occurrence.

   ```text
       6
      / \
     2   8
      \
       4
   ```

8. Dijkstra settles S, A, B, G. After S the costs are A 1 and B 3. A offers G 7, then B improves G to 4. Stopping on discovery would accept 7. A* settles S, B, G because A has priority 7, B has 4 and then G has 4. Both give S → B → G for 4.
