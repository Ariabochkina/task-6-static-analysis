from collections import deque
from collections.abc import Callable, Collection
from threading import Lock

from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse


class AccountManager:
    def __init__(
        self,
        serv: IAuthorizationSource | None,
        server_accounts_data: IAccountDataSource | None,
    ):
        self.exceptions_list: deque[OperationException] = deque()
        self.accounts_lock = Lock()
        self.exceptions_lock = Lock()
        self.active_accounts: dict[str, Account] = {}
        self.init(serv, server_accounts_data)

    @staticmethod
    def get_encoded_password(password: str | None = None) -> str | None:
        return f"encoded_{password}" if password else None

    def init(
        self,
        auth_source: IAuthorizationSource | None,
        data_source: IAccountDataSource | None,
    ) -> None:
        if hasattr(self, "server_auth_data"):
            raise OperationException.from_code(
                OperationResponse.ALREADY_INITIATED
            )
        if not auth_source or not data_source:
            raise OperationException.from_code(OperationResponse.NULL_ARGUMENT)
        self.server_auth_data = auth_source
        self.server_accounts_data = data_source

    def register(
        self, login: str | None, password: str | None
    ) -> Account | None:
        return self._open_session(
            login,
            password,
            self.call_register,
            OperationResponse.ALREADY_INITIATED,
        )

    def login(self, login: str | None, password: str | None) -> Account | None:
        return self._open_session(
            login, password, self.call_login, OperationResponse.ALREADY_LOGGED
        )

    def _open_session(
        self,
        login: str | None,
        password: str | None,
        call: Callable[[str, str], OperationResponse],
        already_active: int,
    ) -> Account | None:
        encoded = self.get_encoded_password(password)
        if not login or encoded is None:
            self.register_exception(
                OperationException.from_code(OperationResponse.NULL_ARGUMENT)
            )
            return None

        with self.accounts_lock:
            if active_account := self.active_accounts.get(login):
                session = (
                    active_account.active_session
                    if already_active == OperationResponse.ALREADY_LOGGED
                    else None
                )
                self.register_exception(
                    OperationException(
                        OperationResponse(already_active, session)
                    )
                )
                return None

            response = call(login, encoded)
            if response.code == OperationResponse.SUCCEED and isinstance(
                response.body, Account
            ):
                self.active_accounts[login] = response.body
                return response.body
            self.register_exception(OperationException(response))
            return None

    def call_register(self, login: str, password: str) -> OperationResponse:
        response = self.server_auth_data.register(login, password)
        return self._account_response(
            login,
            response,
            {OperationResponse.ALREADY_INITIATED},
        )

    def call_login(self, login: str, password: str) -> OperationResponse:
        response = self.server_auth_data.login(login, password)
        return self._account_response(
            login,
            response,
            {
                OperationResponse.NO_USER_INCORRECT_PASSWORD,
                OperationResponse.ALREADY_LOGGED,
            },
        )

    def _account_response(
        self,
        login: str,
        response: OperationResponse,
        accepted_errors: Collection[int],
    ) -> OperationResponse:
        if response.code in accepted_errors or response.code in (
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
        ):
            return response
        if response.code != OperationResponse.SUCCEED:
            return OperationResponse(
                OperationResponse.INCORRECT_RESPONSE, response
            )
        if not isinstance(response.body, int):
            return OperationResponse(
                OperationResponse.INCORRECT_RESPONSE, response
            )

        account = Account(login)
        account.active_session = response.body
        account.init_data_storage(self.server_accounts_data)
        return OperationResponse(OperationResponse.SUCCEED, account)

    def call_logout(self, account: Account) -> OperationResponse:
        session = account.get_active_session()
        if session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE
        response = self.server_auth_data.logout(account.get_login(), session)
        if response.code in (
            OperationResponse.SUCCEED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
            OperationResponse.NOT_LOGGED,
            OperationResponse.INCORRECT_SESSION,
        ):
            return response
        return OperationResponse(
            OperationResponse.INCORRECT_RESPONSE, response
        )

    def logout(self, account: Account | None) -> bool:
        if account is None or not account.get_login():
            self.register_exception(
                OperationException.from_code(OperationResponse.NULL_ARGUMENT)
            )
            return False
        login = account.get_login()
        with self.accounts_lock:
            active_account = self.active_accounts.get(login)
            if active_account is None:
                self.register_exception(
                    OperationException(OperationResponse.NOT_LOGGED_RESPONSE)
                )
                return False
            response = self.call_logout(active_account)
            if response.code == OperationResponse.SUCCEED:
                del self.active_accounts[login]
                return True
            self.register_exception(OperationException(response))
            return False

    def register_exception(self, exception: OperationException) -> None:
        with self.exceptions_lock:
            self.exceptions_list.append(exception)

    def get_exceptions(self) -> list[OperationException]:
        with self.exceptions_lock:
            return list(self.exceptions_list)
