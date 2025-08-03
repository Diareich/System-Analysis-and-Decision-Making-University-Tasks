from math import log2
from typing import List



def getFrequencies():
    sumF = {}
    productF = {}
    combinedF = {}

    for dice1 in range(1, 7):
        for dice2 in range(1, 7):
            sumV = dice1 + dice2
            productV = dice1 * dice2
            combined = f"{sumV}-{productV}"

            sumF[sumV] = sumF.get(sumV, 0) + 1
            productF[productV] = productF.get(productV, 0) + 1
            combinedF[combined] = combinedF.get(combined, 0) + 1

    return sumF, productF, combinedF


def calculateEntropy(distribution: dict) -> float:
    total = sum(distribution.values())
    entropy = 0

    for freq in distribution.values():
        prob = freq / total
        entropy -= prob * log2(prob)

    return entropy


def main() -> List[float]:
    sum, product, combined = getFrequencies()

    combinedEntropy = calculateEntropy(combined)
    sumEntropy = calculateEntropy(sum)
    productEntropy = calculateEntropy(product)

    conditionalEntropy = combinedEntropy - sumEntropy
    info = productEntropy - conditionalEntropy

    return [
        round(combinedEntropy, 2),
        round(sumEntropy, 2),
        round(productEntropy, 2),
        round(conditionalEntropy, 2),
        round(info, 2)
    ]


if __name__ == "__main__":
    results = main()
    print(results)