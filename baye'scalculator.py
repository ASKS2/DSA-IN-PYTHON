def bayes(prior, likelihood, false_positive):
    not_prior = 1 - prior

    evidence = (
        likelihood * prior
        + false_positive * not_prior
    )

    posterior = (likelihood * prior) / evidence

    return posterior

result = bayes(0.01, 0.99, 0.05)

print(result * 100, "%")