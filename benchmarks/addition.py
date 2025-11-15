from operations.factory import OperationFactory
import random


def generate_numbers(n: int):
    return [str(random.uniform(1, 1000)) for _ in range(n)]


def benchmark_addition(n: int):
    strategy = OperationFactory.create("add")
    numbers = generate_numbers(n)
    return strategy.execute(numbers, "add")
