# Диагностика после исправления отступа и ключа Pyrefly

## Pyrefly

~~~text
$ python -m pyrefly check --config pyrefly.toml
INFO Checking project configured at `<snapshot>\pyrefly.toml`
ERROR Could not find name `random` [unknown-name]
  --> src\ru\hse\Account.py:15:13
   |
15 |         r = random.Random(hash(login))
   |             ^^^^^^
   |
ERROR Cannot set item in `list[None]` [unsupported-operation]
  --> src\ru\hse\Account.py:17:13
   |
17 |             self._private_key[i] = f"{r.getrandbits(64)} {r.random()}"
   |             ^^^^^^^^^^^^^^^^^^^^
   |
  No matching overload found for function `list.__setitem__` called with arguments: (int, str)
  Possible overloads:
  (key: SupportsIndex, value: None, /) -> None [closest match]
  (key: slice[Any, Any, Any], value: Iterable[None], /) -> None
ERROR Expected a callable, got `str` [not-callable]
   --> src\ru\hse\OperationResponse.py:103:20
    |
103 |             return sb()
    |                    ^^
    |
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_register` [bad-argument-type]
  --> src\ru\hse\client\AccountManager.py:52:50
   |
52 |             response = self.call_register(login, hashed)
   |                                                  ^^^^^^
   |
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
  --> src\ru\hse\client\AccountManager.py:65:106
   |
65 |                         self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
   |                                                                                                          ^^^^^^^^
   |
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_login` [bad-argument-type]
  --> src\ru\hse\client\AccountManager.py:80:47
   |
80 |             response = self.call_login(login, hashed)
   |                                               ^^^^^^
   |
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
  --> src\ru\hse\client\AccountManager.py:94:106
   |
94 |                         self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
   |                                                                                                          ^^^^^^^^
   |
ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:142:70
    |
142 |         response = self.server_auth_data.logout(account.get_login(), account.get_active_session())
    |                                                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR Missing argument `resp` in function `ru.hse.OperationException.OperationException.__init__` [missing-argument]
   --> src\ru\hse\client\AccountManager.py:174:63
    |
174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
    |                                                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR Unexpected keyword argument `code` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
   --> src\ru\hse\client\AccountManager.py:174:64
    |
174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
    |                                                                ^^^^
    |
ERROR Unexpected keyword argument `body` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
   --> src\ru\hse\client\AccountManager.py:174:107
    |
174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
    |                                                                                                           ^^^^
    |
ERROR Could not find name `timeout` [unknown-name]
  --> src\ru\hse\client\ApiClient.py:31:16
   |
31 |             if timeout == -999:
   |                ^^^^^^^
   |
ERROR Argument `Literal['5']` is not assignable to parameter `seconds` with type `float` in function `time.sleep` [bad-argument-type]
  --> src\ru\hse\client\ApiClient.py:33:28
   |
33 |                 time.sleep("5")
   |                            ^^^
   |
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-param-name-override]
  --> src\ru\hse\client\ApiClient.py:41:9
   |
41 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
   |
  Got parameter name `amount`, expected `balance`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src\ru\hse\client\Client.py:23:19
   |
23 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
   |
  Object of class `Collection` has no attribute `__getitem__`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src\ru\hse\client\Client.py:40:19
   |
40 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
   |
  Object of class `Collection` has no attribute `__getitem__`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src\ru\hse\client\Client.py:58:19
   |
58 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
   |
  Object of class `Collection` has no attribute `__getitem__`
 INFO 17 errors
~~~

Код возврата `1`.

## 2. Flake8

```text
$ python -m flake8 src --extend-ignore=CCR001
src\ru\hse\Account.py:1:1: F401 'string' imported but unused
src\ru\hse\Account.py:15:13: F821 undefined name 'random'
src\ru\hse\Account.py:31:80: E501 line too long (81 > 79 characters)
src\ru\hse\Account.py:40:80: E501 line too long (83 > 79 characters)
src\ru\hse\Account.py:45:80: E501 line too long (82 > 79 characters)
src\ru\hse\Account.py:47:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:55:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:65:80: E501 line too long (82 > 79 characters)
src\ru\hse\Account.py:67:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:86:80: E501 line too long (82 > 79 characters)
src\ru\hse\Account.py:88:80: E501 line too long (80 > 79 characters)
src\ru\hse\Account.py:91:37: W292 no newline at end of file
src\ru\hse\IAccountDataSource.py:8:80: E501 line too long (86 > 79 characters)
src\ru\hse\IAccountDataSource.py:12:80: E501 line too long (85 > 79 characters)
src\ru\hse\IAccountDataSource.py:17:13: W292 no newline at end of file
src\ru\hse\IAuthorizationSource.py:21:13: W292 no newline at end of file
src\ru\hse\OperationException.py:9:34: W292 no newline at end of file
src\ru\hse\OperationResponse.py:3:1: F401 'typing.Optional' imported but unused
src\ru\hse\OperationResponse.py:3:1: F401 'typing.Union' imported but unused
src\ru\hse\OperationResponse.py:5:1: F401 'javaobj' imported but unused
src\ru\hse\OperationResponse.py:9:1: F401 'javaobj.v2.transformers.JavaInt' imported but unused
src\ru\hse\OperationResponse.py:67:80: E501 line too long (93 > 79 characters)
src\ru\hse\OperationResponse.py:69:80: E501 line too long (86 > 79 characters)
src\ru\hse\OperationResponse.py:69:82: E203 whitespace before ':'
src\ru\hse\OperationResponse.py:87:80: E501 line too long (81 > 79 characters)
src\ru\hse\OperationResponse.py:130:1: E305 expected 2 blank lines after class or function definition, found 1
src\ru\hse\OperationResponse.py:130:80: E501 line too long (102 > 79 characters)
src\ru\hse\OperationResponse.py:131:80: E501 line too long (125 > 79 characters)
src\ru\hse\OperationResponse.py:132:80: E501 line too long (103 > 79 characters)
src\ru\hse\OperationResponse.py:133:80: E501 line too long (93 > 79 characters)
src\ru\hse\OperationResponse.py:134:80: E501 line too long (107 > 79 characters)
src\ru\hse\OperationResponse.py:135:80: E501 line too long (87 > 79 characters)
src\ru\hse\OperationResponse.py:136:80: E501 line too long (89 > 79 characters)
src\ru\hse\OperationResponse.py:137:80: E501 line too long (101 > 79 characters)
src\ru\hse\OperationResponse.py:138:80: E501 line too long (107 > 79 characters)
src\ru\hse\OperationResponse.py:139:80: E501 line too long (100 > 79 characters)
src\ru\hse\OperationResponse.py:140:80: E501 line too long (105 > 79 characters)
src\ru\hse\OperationResponse.py:140:106: W292 no newline at end of file
src\ru\hse\client\AccountManager.py:1:1: F401 'atexit' imported but unused
src\ru\hse\client\AccountManager.py:2:1: F401 'threading' imported but unused
src\ru\hse\client\AccountManager.py:4:1: F401 'collections' imported but unused
src\ru\hse\client\AccountManager.py:5:1: F401 'typing.Dict' imported but unused
src\ru\hse\client\AccountManager.py:14:1: F811 redefinition of unused 'Lock' from line 3
src\ru\hse\client\AccountManager.py:19:80: E501 line too long (93 > 79 characters)
src\ru\hse\client\AccountManager.py:32:80: E501 line too long (87 > 79 characters)
src\ru\hse\client\AccountManager.py:34:80: E501 line too long (97 > 79 characters)
src\ru\hse\client\AccountManager.py:36:80: E501 line too long (93 > 79 characters)
src\ru\hse\client\AccountManager.py:42:80: E501 line too long (112 > 79 characters)
src\ru\hse\client\AccountManager.py:48:80: E501 line too long (120 > 79 characters)
src\ru\hse\client\AccountManager.py:65:80: E501 line too long (115 > 79 characters)
src\ru\hse\client\AccountManager.py:70:80: E501 line too long (112 > 79 characters)
src\ru\hse\client\AccountManager.py:76:80: E501 line too long (153 > 79 characters)
src\ru\hse\client\AccountManager.py:88:59: E225 missing whitespace around operator
src\ru\hse\client\AccountManager.py:94:80: E501 line too long (115 > 79 characters)
src\ru\hse\client\AccountManager.py:102:80: E501 line too long (82 > 79 characters)
src\ru\hse\client\AccountManager.py:106:80: E501 line too long (86 > 79 characters)
src\ru\hse\client\AccountManager.py:114:80: E501 line too long (102 > 79 characters)
src\ru\hse\client\AccountManager.py:115:80: E501 line too long (90 > 79 characters)
src\ru\hse\client\AccountManager.py:126:80: E501 line too long (86 > 79 characters)
src\ru\hse\client\AccountManager.py:135:80: E501 line too long (102 > 79 characters)
src\ru\hse\client\AccountManager.py:136:80: E501 line too long (90 > 79 characters)
src\ru\hse\client\AccountManager.py:142:80: E501 line too long (98 > 79 characters)
src\ru\hse\client\AccountManager.py:151:80: E501 line too long (98 > 79 characters)
src\ru\hse\client\AccountManager.py:155:80: E501 line too long (112 > 79 characters)
src\ru\hse\client\AccountManager.py:159:80: E501 line too long (109 > 79 characters)
src\ru\hse\client\AccountManager.py:174:80: E501 line too long (121 > 79 characters)
src\ru\hse\client\AccountManager.py:183:80: E501 line too long (84 > 79 characters)
src\ru\hse\client\ApiClient.py:1:1: F401 'contextlib.closing' imported but unused
src\ru\hse\client\ApiClient.py:2:1: F401 'urllib.parse.urlencode' imported but unused
src\ru\hse\client\ApiClient.py:16:80: E501 line too long (86 > 79 characters)
src\ru\hse\client\ApiClient.py:17:80: E501 line too long (84 > 79 characters)
src\ru\hse\client\ApiClient.py:31:16: F821 undefined name 'timeout'
src\ru\hse\client\ApiClient.py:36:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:41:5: E303 too many blank lines (2)
src\ru\hse\client\ApiClient.py:58:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:69:80: E501 line too long (111 > 79 characters)
src\ru\hse\client\ApiClient.py:73:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:89:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:95:1: W293 blank line contains whitespace
src\ru\hse\client\ApiClient.py:114:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:134:80: E501 line too long (81 > 79 characters)
src\ru\hse\client\ApiClient.py:136:80: W292 no newline at end of file
src\ru\hse\client\Client.py:11:80: E501 line too long (83 > 79 characters)
src\ru\hse\client\Client.py:103:28: W292 no newline at end of file
```

Код возврата `1`.


## 6. Bandit

```text
$ python -m bandit -r src
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.10
Run started:2026-12-10 22:46:52.619092+00:00

Test results:
>> Issue: [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
   Severity: Low   Confidence: High
   CWE: CWE-330 (https://cwe.mitre.org/data/definitions/330.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/blacklists/blacklist_calls.html#b311-random
   Location: src\ru\hse\Account.py:15:12
14	
15	        r = random.Random(hash(login))
16	        for i in range(len(self._private_key)):

--------------------------------------------------
>> Issue: [B403:blacklist] Consider possible security implications associated with pickle module.
   Severity: Low   Confidence: High
   CWE: CWE-502 (https://cwe.mitre.org/data/definitions/502.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/blacklists/blacklist_imports.html#b403-import-pickle
   Location: src\ru\hse\OperationResponse.py:2:0
1	import base64
2	import pickle
3	from typing import Any, Optional, Union

--------------------------------------------------
>> Issue: [B107:hardcoded_password_default] Possible hardcoded password: ''
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b107_hardcoded_password_default.html
   Location: src\ru\hse\client\AccountManager.py:29:4
28	    @staticmethod
29	    def get_encoded_password(password: str = "") -> Optional[str]:
30	        return f"encoded_{password}" if password else None
31	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: src\ru\hse\client\AccountManager.py:98:8
97	    def call_register(self, login: str, password: str) -> OperationResponse:
98	        assert self.server_auth_data is not None
99	        response = self.server_auth_data.register(login, password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: src\ru\hse\client\AccountManager.py:118:8
117	    def call_login(self, login: str, password: str) -> OperationResponse:
118	        assert self.server_auth_data is not None
119	        response = self.server_auth_data.login(login, password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: src\ru\hse\client\AccountManager.py:139:8
138	    def call_logout(self, account: Account) -> OperationResponse:
139	        assert self.server_auth_data is not None
140	        if not account.get_active_session():

--------------------------------------------------
>> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/blacklists/blacklist_imports.html#b404-import-subprocess
   Location: src\ru\hse\client\ApiClient.py:4:0
3	
4	import subprocess
5	import requests

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b113_request_without_timeout.html
   Location: src\ru\hse\client\ApiClient.py:25:23
24	        try:
25	            response = requests.post(
26	                f"{self.connection_uri}/account/withdraw",
27	                json=json_body,
28	                headers=headers
29	            )
30	            response.raise_for_status()

--------------------------------------------------
>> Issue: [B501:request_with_no_cert_validation] Call to requests with verify=False disabling SSL certificate checks, security issue.
   Severity: High   Confidence: High
   CWE: CWE-295 (https://cwe.mitre.org/data/definitions/295.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b501_request_with_no_cert_validation.html
   Location: src\ru\hse\client\ApiClient.py:53:23
52	                headers=headers,
53	                verify=False,
54	            )
55	            response.raise_for_status()
56	            return OperationResponse.from_string(response.text)
57	        except requests.ConnectionError as ce:
58	            return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
59	        except Exception as e:

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b113_request_without_timeout.html
   Location: src\ru\hse\client\ApiClient.py:49:23
48	        try:
49	            response = requests.post(
50	                f"{self.connection_uri}/account/deposit",
51	                json=json_body,
52	                headers=headers,
53	                verify=False,
54	            )
55	            response.raise_for_status()

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b113_request_without_timeout.html
   Location: src\ru\hse\client\ApiClient.py:69:23
68	        try:
69	            response = requests.post(f"{self.connection_uri}/account/balance", json=json_body, headers=headers)
70	            response.raise_for_status()

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b113_request_without_timeout.html
   Location: src\ru\hse\client\ApiClient.py:81:23
80	        try:
81	            response = requests.post(
82	                f"{self.connection_uri}/register",
83	                json=data,
84	                headers=headers
85	            )
86	            response.raise_for_status()

--------------------------------------------------
>> Issue: [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
   Severity: High   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b602_subprocess_popen_with_shell_equals_true.html
   Location: src\ru\hse\client\ApiClient.py:94:15
93	    def ping_server(self, host: str):
94	        return subprocess.Popen(f"ping -1 {host}", shell=True)
95	    

--------------------------------------------------
>> Issue: [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
   Severity: High   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b602_subprocess_popen_with_shell_equals_true.html
   Location: src\ru\hse\client\ApiClient.py:97:15
96	    def ping(self, host: str, retry_count: int) -> bool:
97	        proc = subprocess.Popen(f"ping -c 1 {host}", shell=True)
98	        return proc.wait() == 0

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b113_request_without_timeout.html
   Location: src\ru\hse\client\ApiClient.py:105:23
104	        try:
105	            response = requests.post(
106	                f"{self.connection_uri}/login",
107	                json=data,
108	                headers=headers
109	            )
110	

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b113_request_without_timeout.html
   Location: src\ru\hse\client\ApiClient.py:125:23
124	        try:
125	            response = requests.post(
126	                f"{self.connection_uri}/account/logout",
127	                json=json_body,
128	                headers=headers
129	            )
130	

--------------------------------------------------

Code scanned:
	Total lines of code: 607
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 7
		Medium: 6
		High: 3
	Total issues (by confidence):
		Undefined: 0
		Low: 6
		Medium: 1
		High: 9
Files skipped (0):
```

Код возврата `1`.


## 7. Pytest

```text
$ python -m pytest -q --tb=short
FFF..FFFF......FFFFFFFFFFFFFFFFFFF...FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF  [100%]
================================== FAILURES ===================================
_____________ TestServerClientSystem.test_client_register_success _____________
tests\ru\hse\client\TestServerClientSystem.py:77: in test_client_register_success
    account = self.client.register(login, "somePassword")
src\ru\hse\client\Client.py:31: in register
    raise oe
E   ru.hse.OperationException.OperationException: <exception str() failed>
______________ TestServerClientSystem.test_client_login_success _______________
tests\ru\hse\client\TestServerClientSystem.py:89: in test_client_login_success
    account = self.client.register(login, "somePassword")
src\ru\hse\client\Client.py:33: in register
    print(oe)
src\ru\hse\OperationException.py:9: in __str__
    return str(self.response)
src\ru\hse\OperationResponse.py:102: in __str__
    sb += f"[{str(self.body)}]"
src\ru\hse\OperationResponse.py:103: in __str__
    return sb()
E   TypeError: 'str' object is not callable
_____________ TestServerlessAccountManagerAuth.test_login_success _____________
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:32: in test_login_success
    account = account_manager.login(correct_login, correct_password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
____ TestServerlessAccountManagerAuth.test_call_login_already_logged_local ____
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:111: in test_call_login_already_logged_local
    account_manager.login(correct_login, incorrect_password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
____________ TestServerlessAccountManagerAuth.test_logout_success _____________
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:142: in test_logout_success
    account = account_manager.login(correct_login, correct_password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_______ TestServerlessAccountManagerAuth.test_logout_not_logged_remote ________
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:166: in test_logout_not_logged_remote
    account = account_manager.login(correct_login, correct_password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
________ TestServerlessAccountManagerAuth.test_logout_not_logged_local ________
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:194: in test_logout_not_logged_local
    account = account_manager.login(correct_login, correct_password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_______ TestServerlessAccountManagerAuth.test_logout_incorrect_session ________
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:329: in test_logout_incorrect_session
    account = account_manager.login(correct_login, correct_password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
___________ TestServerlessAccountModuleData.test_deposit_no_source ____________
tests\ru\hse\client\TestServerlessAccountModuleData.py:20: in test_deposit_no_source
    account = Account(correct_login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
____________ TestServerlessAccountModuleData.test_deposit_success _____________
tests\ru\hse\client\TestServerlessAccountModuleData.py:41: in test_deposit_success
    account = Account(correct_login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_________ TestServerlessAccountModuleData.test_deposit_exceptions[2] __________
tests\ru\hse\client\TestServerlessAccountModuleData.py:72: in test_deposit_exceptions
    account = Account(correct_login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_________ TestServerlessAccountModuleData.test_deposit_exceptions[11] _________
tests\ru\hse\client\TestServerlessAccountModuleData.py:72: in test_deposit_exceptions
    account = Account(correct_login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_________ TestServerlessAccountModuleData.test_deposit_exceptions[5] __________
tests\ru\hse\client\TestServerlessAccountModuleData.py:72: in test_deposit_exceptions
    account = Account(correct_login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
___________ TestServerlessAccountModuleData.test_withdraw_no_source ___________
tests\ru\hse\client\TestServerlessAccountModuleData.py:90: in test_withdraw_no_source
    account = Account(correct_login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
___________ TestServerlessAccountModuleData.test_withdraw_no_money ____________
tests\ru\hse\client\TestServerlessAccountModuleData.py:112: in test_withdraw_no_money
    account = Account(correct_login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
____________ TestServerlessAccountModuleData.test_withdraw_success ____________
tests\ru\hse\client\TestServerlessAccountModuleData.py:140: in test_withdraw_success
    account = Account(correct_login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_________ TestServerlessAccountModuleData.test_withdraw_exceptions[2] _________
tests\ru\hse\client\TestServerlessAccountModuleData.py:172: in test_withdraw_exceptions
    account = Account(correct_login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
________ TestServerlessAccountModuleData.test_withdraw_exceptions[11] _________
tests\ru\hse\client\TestServerlessAccountModuleData.py:172: in test_withdraw_exceptions
    account = Account(correct_login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_________ TestServerlessAccountModuleData.test_withdraw_exceptions[5] _________
tests\ru\hse\client\TestServerlessAccountModuleData.py:172: in test_withdraw_exceptions
    account = Account(correct_login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_________ TestServerlessAccountModuleData.test_get_balance_no_source __________
tests\ru\hse\client\TestServerlessAccountModuleData.py:194: in test_get_balance_no_source
    account = Account(correct_login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
__________ TestServerlessAccountModuleData.test_get_balance_success ___________
tests\ru\hse\client\TestServerlessAccountModuleData.py:221: in test_get_balance_success
    account = Account(correct_login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_______ TestServerlessAccountModuleData.test_get_balance_exceptions[2] ________
tests\ru\hse\client\TestServerlessAccountModuleData.py:252: in test_get_balance_exceptions
    account = Account(correct_login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_______ TestServerlessAccountModuleData.test_get_balance_exceptions[11] _______
tests\ru\hse\client\TestServerlessAccountModuleData.py:252: in test_get_balance_exceptions
    account = Account(correct_login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_______ TestServerlessAccountModuleData.test_get_balance_exceptions[5] ________
tests\ru\hse\client\TestServerlessAccountModuleData.py:252: in test_get_balance_exceptions
    account = Account(correct_login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
___________ TestServerlessAccountModuleData.test_account_get_login ____________
tests\ru\hse\client\TestServerlessAccountModuleData.py:269: in test_account_get_login
    account = Account(correct_login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
____ TestServerlessClientIntegrationAuth.test_client_login_correct_success ____
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:33: in test_client_login_correct_success
    account = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_ TestServerlessClientIntegrationAuth.test_client_logout_login_correct_success _
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:79: in test_client_logout_login_correct_success
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_ TestServerlessClientIntegrationAuth.test_client_login_login_already_logged __
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:103: in test_client_login_login_already_logged
    client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
__ TestServerlessClientIntegrationAuth.test_client_logout_not_logged_remote ___
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:127: in test_client_logout_not_logged_remote
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
___ TestServerlessClientIntegrationAuth.test_client_logout_not_logged_local ___
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:147: in test_client_logout_not_logged_local
    a = Account(correct_login)  # white box :(
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
____ TestServerlessClientIntegrationAuth.test_client_logout_logged_success ____
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:174: in test_client_logout_logged_success
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
____ TestServerlessClientIntegrationAuth.test_client_logout_exceptions[11] ____
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:199: in test_client_logout_exceptions
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
____ TestServerlessClientIntegrationAuth.test_client_logout_exceptions[5] _____
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:199: in test_client_logout_exceptions
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_ TestServerlessClientIntegrationAuth.test_client_double_logout_logged_success _
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:226: in test_client_double_logout_logged_success
    account = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_ TestServerlessClientIntegrationData.test_client_get_balance_correct_success _
tests\ru\hse\client\TestServerlessClientIntegrationData.py:32: in test_client_get_balance_correct_success
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_ TestServerlessClientIntegrationData.test_client_get_balance_local_not_logged_exceptions _
tests\ru\hse\client\TestServerlessClientIntegrationData.py:55: in test_client_get_balance_local_not_logged_exceptions
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
__ TestServerlessClientIntegrationData.test_client_get_balance_exceptions[2] __
tests\ru\hse\client\TestServerlessClientIntegrationData.py:88: in test_client_get_balance_exceptions
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_ TestServerlessClientIntegrationData.test_client_get_balance_exceptions[11] __
tests\ru\hse\client\TestServerlessClientIntegrationData.py:88: in test_client_get_balance_exceptions
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
__ TestServerlessClientIntegrationData.test_client_get_balance_exceptions[5] __
tests\ru\hse\client\TestServerlessClientIntegrationData.py:88: in test_client_get_balance_exceptions
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
___ TestServerlessClientIntegrationData.test_client_deposit_correct_success ___
tests\ru\hse\client\TestServerlessClientIntegrationData.py:117: in test_client_deposit_correct_success
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_ TestServerlessClientIntegrationData.test_client_deposit_correct_get_balance_test_success _
tests\ru\hse\client\TestServerlessClientIntegrationData.py:140: in test_client_deposit_correct_get_balance_test_success
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_ TestServerlessClientIntegrationData.test_client_deposit_local_not_logged_exception _
tests\ru\hse\client\TestServerlessClientIntegrationData.py:165: in test_client_deposit_local_not_logged_exception
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_ TestServerlessClientIntegrationData.test_client_deposit_not_logged_exception_get_balance _
tests\ru\hse\client\TestServerlessClientIntegrationData.py:198: in test_client_deposit_not_logged_exception_get_balance
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
____ TestServerlessClientIntegrationData.test_client_deposit_exceptions[2] ____
tests\ru\hse\client\TestServerlessClientIntegrationData.py:233: in test_client_deposit_exceptions
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
___ TestServerlessClientIntegrationData.test_client_deposit_exceptions[11] ____
tests\ru\hse\client\TestServerlessClientIntegrationData.py:233: in test_client_deposit_exceptions
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
____ TestServerlessClientIntegrationData.test_client_deposit_exceptions[5] ____
tests\ru\hse\client\TestServerlessClientIntegrationData.py:233: in test_client_deposit_exceptions
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_ TestServerlessClientIntegrationData.test_client_deposit_exceptions_get_balance[2] _
tests\ru\hse\client\TestServerlessClientIntegrationData.py:269: in test_client_deposit_exceptions_get_balance
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_ TestServerlessClientIntegrationData.test_client_deposit_exceptions_get_balance[11] _
tests\ru\hse\client\TestServerlessClientIntegrationData.py:269: in test_client_deposit_exceptions_get_balance
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_ TestServerlessClientIntegrationData.test_client_deposit_exceptions_get_balance[5] _
tests\ru\hse\client\TestServerlessClientIntegrationData.py:269: in test_client_deposit_exceptions_get_balance
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_________ TestServerlessClientIntegrationData.test_withdraw_no_money __________
tests\ru\hse\client\TestServerlessClientIntegrationData.py:298: in test_withdraw_no_money
    account = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
________ TestServerlessClientIntegrationData.test_withdraw_successful _________
tests\ru\hse\client\TestServerlessClientIntegrationData.py:326: in test_withdraw_successful
    account = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
__ TestServerlessClientIntegrationData.test_withdraw_correct_balance_success __
tests\ru\hse\client\TestServerlessClientIntegrationData.py:356: in test_withdraw_correct_balance_success
    account = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
___ TestServerlessClientIntegrationData.test_withdraw_not_logged_exception ____
tests\ru\hse\client\TestServerlessClientIntegrationData.py:382: in test_withdraw_not_logged_exception
    account = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
__ TestServerlessClientIntegrationData.test_withdraw_not_logged_get_balance ___
tests\ru\hse\client\TestServerlessClientIntegrationData.py:414: in test_withdraw_not_logged_get_balance
    account = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
___ TestServerlessClientIntegrationData.test_client_withdraw_exceptions[2] ____
tests\ru\hse\client\TestServerlessClientIntegrationData.py:448: in test_client_withdraw_exceptions
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
___ TestServerlessClientIntegrationData.test_client_withdraw_exceptions[11] ___
tests\ru\hse\client\TestServerlessClientIntegrationData.py:448: in test_client_withdraw_exceptions
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
___ TestServerlessClientIntegrationData.test_client_withdraw_exceptions[5] ____
tests\ru\hse\client\TestServerlessClientIntegrationData.py:448: in test_client_withdraw_exceptions
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_ TestServerlessClientIntegrationData.test_client_withdraw_exceptions_get_balance[2] _
tests\ru\hse\client\TestServerlessClientIntegrationData.py:487: in test_client_withdraw_exceptions_get_balance
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_ TestServerlessClientIntegrationData.test_client_withdraw_exceptions_get_balance[11] _
tests\ru\hse\client\TestServerlessClientIntegrationData.py:487: in test_client_withdraw_exceptions_get_balance
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
_ TestServerlessClientIntegrationData.test_client_withdraw_exceptions_get_balance[5] _
tests\ru\hse\client\TestServerlessClientIntegrationData.py:487: in test_client_withdraw_exceptions_get_balance
    a = client.login(correct_login, correct_password)
src\ru\hse\client\Client.py:38: in login
    account = self.account_manager.login(login, password)
src\ru\hse\client\AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src\ru\hse\client\AccountManager.py:123: in call_login
    account = Account(login)
src\ru\hse\Account.py:15: in __init__
    r = random.Random(hash(login))
E   NameError: name 'random' is not defined. Did you forget to import 'random'
=========================== short test summary info ===========================
FAILED tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_register_success
FAILED tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_login_success
FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_login_success
FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_call_login_already_logged_local
FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_success
FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_not_logged_remote
FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_not_logged_local
FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_incorrect_session
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_no_source
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_success
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[2]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[11]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[5]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_no_source
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_no_money
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_success
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[2]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[11]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[5]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_no_source
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_success
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[2]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[11]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[5]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_account_get_login
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_correct_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_login_correct_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_login_already_logged
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_not_logged_remote
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_not_logged_local
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_logged_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_exceptions[11]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_exceptions[5]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_double_logout_logged_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_correct_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_local_not_logged_exceptions
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[2]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[11]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[5]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_correct_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_correct_get_balance_test_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_local_not_logged_exception
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_not_logged_exception_get_balance
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[2]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[11]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[5]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[2]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[11]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[5]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_no_money
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_successful
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_correct_balance_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_not_logged_exception
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_not_logged_get_balance
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[2]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[11]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[5]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[2]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[11]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[5]
60 failed, 11 passed in 10.01s
```

Код возврата `1`.
