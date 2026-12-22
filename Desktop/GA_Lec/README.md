# Genetic Algorithm: Step-by-Step Optimization

A simple Python implementation of a Genetic Algorithm (GA) that demonstrates how an optimization problem can be solved through binary encoding, selection, crossover, and mutation.

## Problem

The goal is to maximize the function:

\[
f(x) = 2x + 3
\]

### Parameters

- Population size: 4
- Chromosome length: 5 bits
- Encoding: Binary
- Maximum possible value of `x`: 31

## Algorithm Steps

The notebook follows these Genetic Algorithm steps:

1. **Initialization:** Create an initial population of binary chromosomes.
2. **Fitness Calculation:** Convert each chromosome to decimal and calculate its fitness using `f(x) = 2x + 3`.
3. **Selection:** Calculate selection probabilities using the roulette-wheel method.
4. **Crossover:** Apply single-point crossover after the second bit.
5. **Mutation:** Flip the third bit from the left in both offspring.
6. **New Population:** Combine the selected parents with the new offspring.

## Iterations and Stopping Condition

The algorithm runs for three iterations.

| Iteration | Best Fitness |
| --------- | ------------ |
| 1         | 55           |
| 2         | 63           |
| 3         | 63           |

The algorithm stops after Iteration 3 because the best fitness remains **63**, showing no improvement compared with Iteration 2.

## Final Result

- **Best chromosome:** `11110`
- **Decimal value:** 30
- **Best fitness:** 63

\[
f(30) = 2(30) + 3 = 63
\]

Although the theoretical maximum fitness is 65, this particular run reaches 63 and stops because there is no further improvement.

## Implementation Notes

The parent selections, crossover points, and mutation positions are fixed to reproduce the exercise calculations consistently. This makes the implementation easier to follow and compare with the lecture.

## Technologies

- Python
- Jupyter Notebook

## Usage

Open `Genetic_Algorithm_Step_by_Step_Optimization.ipynb` in Jupyter Notebook or JupyterLab and run the cells in order.
