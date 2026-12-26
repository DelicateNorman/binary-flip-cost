# Checks and limitations

## Scope and normalization

- The error is an unconditional agreement probability under the stationary distribution. For a binary signal it fixes the uncentered autocorrelation. Stationary two-time binary marginals are symmetric, so time ordering at a single lag need not reveal an asymmetric current.
- All states are even under reversal, and the process is autonomous. Discrete transition matrices with negative eigenvalues can nearly alternate in detailed balance and are outside this setting. For an equilibrium continuous-time chain the semigroup is positive semidefinite, giving error at least 1/2 by the sign correlation. This agrees with the distinction.
- The entropy budget counts each undirected pair once. The local quadratic entropy contributions each carry a factor of one half when both directed orientations are summed.

## Analytical proof

- The two-time product in Section 7 removes the large symmetric generator from the initial sign comparison. No bound on the energy of the original binary indicator is assumed.
- The calibration function can also be written as twice Owen's T function at normal quantile z and parameter a. Its value and partial derivatives yield the constant integral in Section 4. The cutoff is required when differentiating the spatial weight near extreme predictions. The budget identity itself only uses the first spatial derivative.
- In the small-edge argument both oriented remainders have the same lower bound using the largest retained endpoint curvature minus its oscillation. For larger jumps use absolute current bounded by twice the symmetric flow. Missing the large-edge term would reduce the argument to a diffusion approximation.
- The normalization is constant in time at each state. The triangle inequality for time norms gives the energy bound without a pointwise lower bound on occupation or a uniform degree bound. With the chosen cutoffs the three symmetric contributions are of orders ε^(3/20), ε^(1/20) and ε^(3/4). The estimates do not reach the proposed next order.
- An independent review of Sections 1–10 checked the constants, endpoint identities, both orientations of every edge and all cutoff exponents. The accompanying Owen T test uses four asymmetric generators and three truncation values each. A cubic time substitution resolves the initial boundary. Maximum numerical discrepancy in that review was below 1e−14.

## Ring checks

- The finite rate calibration uses mean drift v and traffic mv coth(S/(2mv)). Pairing the odd modes leaves at most one Nyquist mode, which is always inside the omitted tail. The script verifies strict improvement intervals, including an example with two hundred million states.
- All six improved error values were recomputed numerically using the displacement characteristic function in complex arithmetic at 65 digits, with an extended cutoff. The first was also evaluated using the Poisson difference law. Separate tests include 24 finite propagator comparisons, 10 derivative checks and 23 altered or insufficient records.
- The analytical ring argument takes a separate large-ring limit for each fixed S before increasing S. The six displayed examples use a specific size rule and do not certify a uniform expansion for that rule.
