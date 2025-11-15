from decimal import Decimal
from operations.base import OperationStrategy
from operations.factory import OperationFactory


@OperationFactory.register("add")
class AdditionStrategy(OperationStrategy):

    def execute_chunk(self, chunk):
        total = Decimal(0)
        for n in chunk:
            total += n
        return total

    def aggregate_chunks(self, results):
        total = Decimal(0)
        for r in results:
            total += r
        return total
