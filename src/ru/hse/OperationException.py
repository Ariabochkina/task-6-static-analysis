from ru.hse.OperationResponse import OperationResponse


class OperationException(Exception):
    def __init__(self, resp: OperationResponse):
        super().__init__(resp)
        self.response = resp

    @classmethod
    def from_code(cls, code: int) -> "OperationException":
        return cls(OperationResponse(code))

    def to_result_string(self) -> str:
        return self.response.to_result_string()

    def __str__(self) -> str:
        return str(self.response)
