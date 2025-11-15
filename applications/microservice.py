from fastapi import FastAPI, HTTPException
import metrics.metrics

from exceptions.operation_error import OperationError
from operations.factory import OperationFactory
from services.operation_service import OperationService
from dto.operation_result import OperationResultDTO
import operations.addition

app = FastAPI()


@app.post("/calculate/{operation}", response_model=OperationResultDTO)
def calculate(operation: str, items: list[str]):
    # Wrong operation name
    try:
        strategy = OperationFactory.create(operation)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    service = OperationService(strategy)

    # Bad numbers or malformed input
    try:
        domain_result = service.calculate(items, operation)
    except OperationError as e:
        raise HTTPException(status_code=400, detail=str(e))

    # Convert domain → DTO using new factory method
    return OperationResultDTO.from_model(domain_result, operation)
