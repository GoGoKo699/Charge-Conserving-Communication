# How many excitations remove the communication penalty?

[Overview](../README.md) · [Starting result](05-exact-optimum.md) · [Finite check](../verification/check_charge_window.py)

## The transition

Keep the selectable initial split and an arbitrary requested interior charge from the [finite optimum](05-exact-optimum.md). Let q tend to infinity and K ≥ 3. Divide the optimal rank by the central binomial coefficient for q, the upper bound obtained by ignoring charge endpoints. If K/√q tends to a positive finite c, this fraction tends to

```math
F(c)=\frac{\sqrt{2\pi}}{c}\sum_{j\ge0}\exp\!\left(-\frac{\pi^2(j+1/2)^2}{2c^2}\right).
```

The endpoints F(0)=0 and F(∞)=1 also give the limits for those respective scalings. Thus the square-root number of excitations matters even with arbitrary feedback and all possible choices of direction. For a maximally entangled target of that benchmark rank, the same fraction is the optimal squared fidelity.

## A walk with an endpoint correction

Put m = K−1 and divide the recurrence at time a by 2ᵃ. It starts at the all-ones vector. Its linear part P averages the two neighbors, using zero at 0 and a copy of coordinate m at m+1. The remaining forcing acts only at m. It is nonnegative and at most 2^(−a−1) per step. It vanishes for a < m because the left boundary has not yet reached coordinate m, which is then one. Since P is substochastic the accumulated error in every coordinate is at most 2^(−m).

For angles θⱼ = (2j+1)π/(2m+1), 0 ≤ j < m, the vectors sin(k θⱼ) on sites k=1,…,m diagonalize P with eigenvalue cos θⱼ. They satisfy the two boundary conditions. Summing the finite trigonometric series gives squared norm (2m+1)/4 and coordinate sum cot(θⱼ/2)/2. Consequently

```math
(P^q\mathbf 1)_1=\frac{2}{2m+1}\sum_j(1+\cos\theta_j)(\cos\theta_j)^q.
```

At the stated positive finite scaling the endpoint correction is o(1/√q). For angles below π/2 the powers are dominated by exp(−q θ²/2), giving a summable Gaussian bound in j. For angles above π/2 use the same estimate in π−θ and the extra factor 1+cos θ ≤ (π−θ)²/2. Those terms are o(1/√q) even for odd q. Multiplying by √(πq/2) from Stirling's formula gives F.

## Checking both sides

Gaussian Poisson summation, or the Fourier series of a periodized Gaussian at half a period, gives

```math
F(c)=1+2\sum_{\ell\ge1}(-1)^\ell\exp(-2c^2\ell^2).
```

The alternating series is strictly below one for every finite c and tends to one as c grows. The original positive series tends to zero as c decreases to zero. Extra excitations can be parked permanently on one side while simulating a smaller-budget protocol. Since the optimum is the same for each interior charge, the rank is nondecreasing in K. Comparison with fixed positive ratios now gives both endpoint limits, including bounded K where the additive walk estimate alone would be too weak. Subsequences give the necessity of K/√q tending to infinity for full recovery.
