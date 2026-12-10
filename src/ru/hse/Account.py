from collections.abc import Callable, Collection

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.OperationResponse import OperationResponse


class Account:
    def __init__(self, login: str):
        self.storage: IAccountDataSource | None = None
        self.login = login
        self.active_session: int | None = None

    def get_login(self) -> str:
        return self.login

    def get_active_session(self) -> int | None:
        return self.active_session

    def withdraw(self, amount: float) -> OperationResponse:
        return self._balance_operation(
            lambda storage, login, session: storage.withdraw(
                login, session, amount
            ),
            {OperationResponse.SUCCEED, OperationResponse.NO_MONEY},
            accepts_incorrect_session=True,
        )

    def deposit(self, amount: float) -> OperationResponse:
        return self._balance_operation(
            lambda storage, login, session: storage.deposit(
                login, session, amount
            ),
            {OperationResponse.SUCCEED},
        )

    def get_balance(self) -> OperationResponse:
        return self._balance_operation(
            lambda storage, login, session: storage.get_balance(
                login, session
            ),
            {OperationResponse.SUCCEED},
            accepts_incorrect_session=True,
        )

    def _balance_operation(
        self,
        operation: Callable[[IAccountDataSource, str, int], OperationResponse],
        numeric_codes: Collection[int],
        *,
        accepts_incorrect_session: bool = False,
    ) -> OperationResponse:
        if self.storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE

        response = operation(self.storage, self.login, self.active_session)
        if (
            accepts_incorrect_session
            and response.code == OperationResponse.INCORRECT_SESSION
        ):
            return OperationResponse.INCORRECT_SESSION_RESPONSE
        return self._balance_response(response, numeric_codes)

    @staticmethod
    def _balance_response(
        response: OperationResponse, numeric_codes: Collection[int]
    ) -> OperationResponse:
        if response.code == OperationResponse.CONNECTION_ERROR:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if response.code == OperationResponse.NOT_LOGGED:
            return OperationResponse.NOT_LOGGED_RESPONSE
        if response.code == OperationResponse.UNDEFINED_ERROR:
            return response
        if response.code in numeric_codes and isinstance(response.body, float):
            return response
        return OperationResponse(
            OperationResponse.INCORRECT_RESPONSE, response
        )

    def init_data_storage(self, accounts_data: IAccountDataSource) -> None:
        self.storage = accounts_data
