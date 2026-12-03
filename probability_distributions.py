import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)


# Generate 10,000 samples from each distribution
bernoulli = np.random.binomial(1, 0.7, 10000)

binomial = np.random.binomial(10, 0.7, 10000)

gaussian = np.random.normal(50, 10, 10000)

uniform = np.random.uniform(0, 10, 10000)



# Plot all distributions
fig, axes = plt.subplots(2, 2, figsize=(12, 8))


# Bernoulli
axes[0, 0].hist(
    bernoulli,
    bins=[-0.5, 0.5, 1.5],
    edgecolor="black",
    density=True
)
axes[0, 0].set_title("Bernoulli (p=0.7)")
axes[0, 0].set_xticks([0, 1])

# Binomial
axes[0, 1].hist(
    binomial,
    bins=np.arange(-0.5, 11.5, 1),
    edgecolor="black",
    density=True
)
axes[0, 1].set_title("Binomial (n=10, p=0.7)")
axes[0, 1].set_xticks(range(11))

# Gaussian
axes[1, 0].hist(
    gaussian,
    bins=50,
    edgecolor="black",
    density=True
)
axes[1, 0].set_title("Gaussian (mean=50, std=10)")

# Uniform
axes[1, 1].hist(
    uniform,
    bins=50,
    edgecolor="black",
    density=True
)
axes[1, 1].set_title("Uniform (0, 10)")

plt.tight_layout()
plt.show()