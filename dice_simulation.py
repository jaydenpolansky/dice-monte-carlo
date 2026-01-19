# =============================================================================
# Dice Roll Monte Carlo Simulation
# =============================================================================
# Description: Simulates rolling multiple dice using a Monte Carlo approach to
#              estimate the probability distribution of their sums. Compares
#              empirical results to theoretical probabilities and computes
#              summary statistics including mean, variance, and confidence
#              intervals using custom data structures.
#
# Author: Jayden Polansky
# =============================================================================

import random
from collections import deque
from itertools import product


# =============================================================================
# Data Structures
# =============================================================================

class MaxHeap:
    """
    A max-heap implementation for efficiently finding the largest elements.
    Used here to identify the most frequent dice sum outcomes.
    """
    
    def __init__(self):
        self.heap_list = []

    def size(self):
        """Return the number of elements in the heap."""
        return len(self.heap_list)

    def parent(self, index):
        """Return the parent index of a given node."""
        return (index - 1) // 2

    def l_child(self, index):
        """Return the left child index of a given node."""
        return 2 * index + 1

    def r_child(self, index):
        """Return the right child index of a given node."""
        return 2 * index + 2

    def swap(self, i, j):
        """Swap two elements in the heap."""
        self.heap_list[i], self.heap_list[j] = self.heap_list[j], self.heap_list[i]

    def insert(self, element):
        """Insert an element and maintain heap property by bubbling up."""
        self.heap_list.append(element)
        current = self.size() - 1

        while current > 0 and self.heap_list[current] > self.heap_list[self.parent(current)]:
            self.swap(current, self.parent(current))
            current = self.parent(current)

    def max_heapify(self, i):
        """Restore heap property by bubbling down from index i."""
        l = self.l_child(i)
        r = self.r_child(i)
        largest = i

        if l < self.size() and self.heap_list[l] > self.heap_list[largest]:
            largest = l
        if r < self.size() and self.heap_list[r] > self.heap_list[largest]:
            largest = r
        if largest != i:
            self.swap(i, largest)
            self.max_heapify(largest)

    def extract_max(self):
        """Remove and return the maximum element from the heap."""
        if self.size() == 0:
            return None
        
        max_val = self.heap_list[0]
        self.swap(0, self.size() - 1)
        self.heap_list.pop()
        
        if self.size() > 0:
            self.max_heapify(0)
        
        return max_val

    def __str__(self):
        return str(self.heap_list)


# =============================================================================
# Simulation Functions
# =============================================================================

def simulate_dice(num_dice, num_trials):
    """
    Simulate rolling multiple dice many times.
    
    Args:
        num_dice: Number of dice to roll each trial
        num_trials: Number of times to repeat the experiment
    
    Returns:
        List of sums from each trial
    """
    results = []
    for _ in range(num_trials):
        total = sum(random.randint(1, 6) for _ in range(num_dice))
        results.append(total)
    return results


def make_histogram(data):
    """
    Count the frequency of each value in the data.
    
    Args:
        data: List of values
    
    Returns:
        Dictionary mapping values to their counts
    """
    freq = {}
    for value in data:
        freq[value] = freq.get(value, 0) + 1
    return freq


def make_probabilities(freq_dict, total):
    """
    Convert frequency counts to probabilities.
    
    Args:
        freq_dict: Dictionary of value frequencies
        total: Total number of observations
    
    Returns:
        Dictionary mapping values to probabilities
    """
    return {key: count / total for key, count in freq_dict.items()}


# =============================================================================
# Theoretical Calculations
# =============================================================================

def theoretical_probs(num_dice):
    """
    Compute exact theoretical probabilities for all possible dice sums.
    
    Uses combinatorics to enumerate all possible outcomes.
    
    Args:
        num_dice: Number of dice
    
    Returns:
        Dictionary mapping each possible sum to its true probability
    """
    # Generate all possible combinations of dice rolls
    outcomes = [sum(p) for p in product(range(1, 7), repeat=num_dice)]
    total = len(outcomes)
    freq = make_histogram(outcomes)
    return make_probabilities(freq, total)


# =============================================================================
# Statistical Functions
# =============================================================================

def get_stats(data):
    """
    Compute mean and sample variance of the data.
    
    Args:
        data: List of numeric values
    
    Returns:
        Tuple of (mean, variance)
    """
    n = len(data)
    mean = sum(data) / n
    variance = sum((x - mean) ** 2 for x in data) / (n - 1)
    return mean, variance


def confidence_interval(means):
    """
    Compute a 95% confidence interval for the population mean.
    
    Args:
        means: List of sample means from multiple batches
    
    Returns:
        Tuple of (lower_bound, upper_bound)
    """
    n = len(means)
    avg = sum(means) / n
    sd = (sum((m - avg) ** 2 for m in means) / (n - 1)) ** 0.5
    z = 1.96  # z-score for 95% confidence
    margin = z * sd / (n ** 0.5)
    return (avg - margin, avg + margin)


# =============================================================================
# Analysis Functions
# =============================================================================

def top_outcomes(freq_dict, k):
    """
    Find the k most frequent outcomes using a max-heap.
    
    Args:
        freq_dict: Dictionary mapping outcomes to frequencies
        k: Number of top outcomes to return
    
    Returns:
        List of (outcome, count) tuples for the k most frequent
    """
    heap = MaxHeap()

    # Insert (count, value) tuples so largest counts have priority
    for value, count in freq_dict.items():
        heap.insert((count, value))

    top = []
    for _ in range(k):
        if heap.size() == 0:
            break
        count, value = heap.extract_max()
        top.append((value, count))

    return top


def batch_simulations(num_batches, num_dice, num_trials):
    """
    Run multiple independent simulations and collect their means.
    
    Uses a deque to manage simulation tasks.
    
    Args:
        num_batches: Number of independent simulations
        num_dice: Number of dice per roll
        num_trials: Number of rolls per simulation
    
    Returns:
        List of mean values from each batch
    """
    tasks = deque([(num_dice, num_trials) for _ in range(num_batches)])
    batch_means = []

    while tasks:
        dice, trials = tasks.popleft()
        data = simulate_dice(dice, trials)
        mean, _ = get_stats(data)
        batch_means.append(mean)

    return batch_means


# =============================================================================
# Main Program
# =============================================================================

def main():
    # Simulation parameters
    num_dice = 5
    num_trials = 100000
    num_batches = 5

    print("=" * 60)
    print("DICE ROLL MONTE CARLO SIMULATION")
    print("=" * 60)

    # Run simulation
    print(f"\nSimulating {num_trials:,} rolls with {num_dice} dice...")
    data = simulate_dice(num_dice, num_trials)
    
    # Analyze results
    freq = make_histogram(data)
    probs = make_probabilities(freq, num_trials)
    theo = theoretical_probs(num_dice)
    mean, var = get_stats(data)

    # Display summary statistics
    print(f"\n{'SUMMARY STATISTICS':^60}")
    print("-" * 60)
    print(f"  Empirical Mean:     {mean:.4f}")
    print(f"  Empirical Variance: {var:.4f}")
    print(f"  Theoretical Mean:   {3.5 * num_dice:.4f}")

    # Show top outcomes using heap
    print(f"\n{'TOP 5 MOST FREQUENT SUMS':^60}")
    print("-" * 60)
    for val, count in top_outcomes(freq, 5):
        pct = count / num_trials * 100
        print(f"  Sum {val:2d}: {count:,} times ({pct:.2f}%)")

    # Compare empirical vs theoretical probabilities
    print(f"\n{'EMPIRICAL VS THEORETICAL PROBABILITIES':^60}")
    print("-" * 60)
    print(f"  {'Sum':<8} {'Empirical':<12} {'Theoretical':<12} {'Difference':<12}")
    for key in sorted(probs.keys()):
        emp = probs[key]
        the = theo.get(key, 0)
        diff = abs(emp - the)
        print(f"  {key:<8} {emp:<12.4f} {the:<12.4f} {diff:<12.4f}")

    # Run batch simulations for confidence interval
    print(f"\n{'CONFIDENCE INTERVAL (from {0} batches)':^60}".format(num_batches))
    print("-" * 60)
    batch_means = batch_simulations(num_batches, num_dice, num_trials)
    ci_low, ci_high = confidence_interval(batch_means)
    print(f"  Batch means: {[f'{m:.4f}' for m in batch_means]}")
    print(f"  95% CI for mean sum: ({ci_low:.4f}, {ci_high:.4f})")


if __name__ == "__main__":
    main()
