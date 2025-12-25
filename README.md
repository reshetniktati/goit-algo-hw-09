# Coins change: Greedy vs Dynamic Programming

## Task
We have coin denominations `[50, 25, 10, 5, 2, 1]`.  
Implement two functions to return change for a given amount:

1. `find_coins_greedy(amount)` — greedy algorithm: always take the largest possible coin first.
2. `find_min_coins(amount)` — dynamic programming: find the solution with the **minimum number of coins**.

Also compare their efficiency (time or Big-O), especially for large amounts.

---

## Solutions

### 1) Greedy (`find_coins_greedy`)
**Idea:** take as many coins of the largest denomination as possible, then proceed to the next smaller coin.

**Complexity:**
- Time: `O(k)` where `k` is number of coin types (here `k = 6`)
- Memory: `O(1)` (besides the output)

**Pros:**
- Very fast and simple.
- Works optimally for many “canonical” coin systems (including typical currency sets).

**Cons:**
- Not always optimal for arbitrary coin sets (can fail to produce the minimum number of coins if denominations are “tricky”).

---

### 2) Dynamic Programming (`find_min_coins`)
**Idea:** compute the minimum number of coins for every sum from `1..amount`:
`dp[s] = min(dp[s - coin] + 1)` for all `coin <= s`.
Then reconstruct the chosen coins.

**Complexity:**
- Time: `O(amount * k)`  
- Memory: `O(amount)`

**Pros:**
- Guarantees the minimum number of coins for any denomination set (as long as solution exists).

**Cons:**
- For very large `amount`, it becomes much slower and uses more memory than greedy.

---

## Performance comparison (practical observation)
For small amounts, both algorithms are fast.
For large amounts:
- Greedy stays nearly constant-time because it only loops over 6 coin types.
- DP grows linearly with `amount` (multiplied by number of coins), so it slows down significantly.

**Conclusion:**  
For this specific coin set `[50, 25, 10, 5, 2, 1]`, greedy is usually the best choice in production касової системи because it is extremely fast and (for this set) produces optimal change.  
Dynamic programming is useful when coin sets are arbitrary and optimality must be guaranteed, but it is less efficient for large sums due to `O(amount * k)` time and `O(amount)` memory.
