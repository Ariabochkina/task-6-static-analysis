# Дополнительный вывод анализаторов тестов

Срабатывания описаны в [аналитической части](../../отчет/Аналитическая.md).

## Vulture

~~~text
$ python -m vulture tests
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:23: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:48: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:92: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:126: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:169: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:172: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:198: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:201: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:237: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:240: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:425: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountManagerAuth.py:428: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:44: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:89: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:143: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:182: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:183: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:227: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:278: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessAccountModuleData.py:321: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:24: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:55: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:80: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:83: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:86: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:110: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:141: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:144: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:201: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:204: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:232: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:235: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:265: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:268: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:24: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:27: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:53: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:56: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:59: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:101: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:104: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:140: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:143: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:167: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:170: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:173: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:199: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:202: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:205: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:240: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:243: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:246: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:249: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:252: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:292: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:295: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:332: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:336: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:339: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:342: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:373: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:376: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:409: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:412: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:415: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:442: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:445: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:448: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:451: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:477: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:480: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:483: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:516: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:519: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:522: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:525: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:528: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:567: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:570: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:610: unused attribute 'side_effect' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:614: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:617: unused attribute 'return_value' (60% confidence)
tests\ru\hse\client\TestServerlessClientIntegrationData.py:620: unused attribute 'return_value' (60% confidence)
~~~

Код возврата `3`.

## Bandit

~~~text
$ python -m bandit -r tests --ignore-nosec
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.10
Run started:2026-12-10 23:03:26.560581+00:00

Test results:
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\TestOperationResponse.py:12:4
11	
12	    assert decoded.code == response.code
13	    assert decoded.body == body

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\TestOperationResponse.py:13:4
12	    assert decoded.code == response.code
13	    assert decoded.body == body
14	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\TestOperationResponse.py:19:4
18	
19	    assert response.code == OperationResponse.UNDEFINED_ERROR
20	    assert response.body == "2|!!!"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\TestOperationResponse.py:20:4
19	    assert response.code == OperationResponse.UNDEFINED_ERROR
20	    assert response.body == "2|!!!"

--------------------------------------------------
>> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/blacklists/blacklist_imports.html#b404-import-subprocess
   Location: tests\ru\hse\client\TestServerClientSystem.py:7:0
6	# The test starts the bundled Java server as a child process.
7	import subprocess  # nosec B404
8	import time

--------------------------------------------------
>> Issue: [B603:subprocess_without_shell_equals_true] subprocess call - check for execution of untrusted input.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b603_subprocess_without_shell_equals_true.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:56:17
55	            # Java and the JAR use absolute paths, and the port is generated locally.
56	            with subprocess.Popen(  # nosec B603
57	                [str(java_path), "-jar", str(jar), str(port)],
58	                cwd=run_dir,
59	                stdin=subprocess.PIPE,
60	                stdout=log,
61	                stderr=subprocess.STDOUT,
62	                text=True,
63	            ) as process:
64	                try:

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:86:8
85	
86	        assert account is not None
87	        assert account.active_session is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:87:8
86	        assert account is not None
87	        assert account.active_session is not None
88	        assert client.logout(account)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:88:8
87	        assert account.active_session is not None
88	        assert client.logout(account)
89	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:94:8
93	        account = client.register(login, "somePassword")
94	        assert account is not None
95	        assert client.logout(account)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:95:8
94	        assert account is not None
95	        assert client.logout(account)
96	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:99:8
98	
99	        assert account is not None
100	        assert account.active_session is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:100:8
99	        assert account is not None
100	        assert account.active_session is not None
101	        assert client.logout(account)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:101:8
100	        assert account.active_session is not None
101	        assert client.logout(account)
102	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:106:8
105	        account = client.register(f"balance_{uuid4().hex}", "somePassword")
106	        assert account is not None
107	        try:

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:109:12
108	            starting_balance = client.get_balance(account)
109	            assert client.deposit(account, 20.0) == starting_balance + 20.0
110	            assert client.withdraw(account, 5.0) == starting_balance + 15.0

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:110:12
109	            assert client.deposit(account, 20.0) == starting_balance + 20.0
110	            assert client.withdraw(account, 5.0) == starting_balance + 15.0
111	            assert client.get_balance(account) == starting_balance + 15.0

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerClientSystem.py:111:12
110	            assert client.withdraw(account, 5.0) == starting_balance + 15.0
111	            assert client.get_balance(account) == starting_balance + 15.0
112	        finally:

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:19:27
18	        correct_login = "user"
19	        correct_password = "somePassword"
20	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:34:8
33	        # assert
34	        assert account is not None, "Account is null after succeed login"
35	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:35:8
34	        assert account is not None, "Account is null after succeed login"
35	        assert (
36	            account.active_session == correct_session
37	        ), "Account session is incorrect"
38	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:38:8
37	        ), "Account session is incorrect"
38	        assert (
39	            len(account_manager.get_exceptions()) == 0
40	        ), "Exceptions should be empty after successful login"
41	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'wrongPassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:45:29
44	        correct_login = "user"
45	        incorrect_password = "wrongPassword"  # Исправлено: должно отличаться от корректного пароля в коде Java (в оригинале оба были somePassword)
46	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:65:8
64	        # assert
65	        assert (
66	            account is None
67	        ), "Account is not null after login with invalid credentials"
68	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:68:8
67	        ), "Account is not null after login with invalid credentials"
68	        assert (
69	            len(exceptions) == 1
70	        ), "AccountManager contains 0 or >1 exceptions after incorrect credentials login"
71	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:74:12
73	            response = exc.response
74	            assert (
75	                response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD
76	            ), "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
77	            assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:77:12
76	            ), "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
77	            assert (
78	                response.body is None
79	            ), "Response body is not null after incorrect credentials call of login"
80	        else:

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:88:29
87	        correct_login = "user"
88	        incorrect_password = "somePassword"
89	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:105:8
104	        # Asserts
105	        assert (
106	            account is None
107	        ), "Account не должен быть создан при уже существующей авторизации"
108	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:108:8
107	        ), "Account не должен быть создан при уже существующей авторизации"
108	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
109	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:109:8
108	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
109	        assert isinstance(
110	            exc, OperationException
111	        ), "Исключение должно быть типа OperationException"
112	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:112:8
111	        ), "Исключение должно быть типа OperationException"
112	        assert (
113	            exc.response.body == correct_session
114	        ), f"Session_id в ответе отличается от {correct_session}"
115	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:115:8
114	        ), f"Session_id в ответе отличается от {correct_session}"
115	        assert (
116	            exc.response.code == OperationResponse.ALREADY_LOGGED
117	        ), "Неверный код ошибки ALREADY_LOGGED"
118	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:122:29
121	        correct_login = "user"
122	        incorrect_password = "somePassword"
123	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:145:8
144	        # Asserts аналогичны предыдущему тесту с поправкой на локальный кеш:
145	        assert (
146	            account is None
147	        ), "Account is not null after already logged state from local cache for login"
148	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:148:8
147	        ), "Account is not null after already logged state from local cache for login"
148	        assert (
149	            len(exceptions) == 1
150	        ), "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
151	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:151:8
150	        ), "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
151	        assert isinstance(
152	            exc, OperationException
153	        ), "Response is null after already logged state from local cache for login"
154	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:154:8
153	        ), "Response is null after already logged state from local cache for login"
154	        assert (
155	            exc.response.body == correct_session
156	        ), "Response body is equal to already logged session after already logged state from local cache for login"
157	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:157:8
156	        ), "Response body is equal to already logged session after already logged state from local cache for login"
157	        assert (
158	            exc.response.code == OperationResponse.ALREADY_LOGGED
159	        ), "Response code is not ALREADY LOGGED after already logged state from local cache for login"
160	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:165:27
164	        correct_login = "user"
165	        correct_password = "somePassword"
166	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:184:8
183	        # assert
184	        assert (
185	            logout_result is True
186	        ), "False returned after succeed call of logout on correct state and credentials"
187	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:187:8
186	        ), "False returned after succeed call of logout on correct state and credentials"
187	        assert (
188	            len(account_manager.get_exceptions()) == 0
189	        ), "Exceptions happens during succeed call of logout on correct state and credentials"
190	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:194:27
193	        correct_login = "user"
194	        correct_password = "somePassword"
195	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:214:8
213	        # assert
214	        assert (
215	            logout_result is False
216	        ), "Logout result is true for not_logged code from remote server during logout"
217	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:217:8
216	        ), "Logout result is true for not_logged code from remote server during logout"
217	        assert (
218	            len(account_manager.get_exceptions()) == 1
219	        ), "There are 0 or >1 exceptions for not_logged code from remote server during logout"
220	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:220:8
219	        ), "There are 0 or >1 exceptions for not_logged code from remote server during logout"
220	        assert (
221	            exc.response is not None
222	        ), "Response is null for not_logged code from remote server during logout"
223	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:223:8
222	        ), "Response is null for not_logged code from remote server during logout"
223	        assert (
224	            exc.response.body is None
225	        ), "Response body is null for NOT LOGGED not_logged code from remote server during logout"
226	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:226:8
225	        ), "Response body is null for NOT LOGGED not_logged code from remote server during logout"
226	        assert (
227	            exc.response.code == OperationResponse.NOT_LOGGED
228	        ), "Response code is not NOT LOGGED not_logged code from remote server during logout"
229	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:233:27
232	        correct_login = "user"
233	        correct_password = "somePassword"
234	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:256:8
255	        # assert
256	        assert (
257	            logout_result is False
258	        ), "Logout result is true for logout call with no account in cache"
259	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:259:8
258	        ), "Logout result is true for logout call with no account in cache"
259	        assert (
260	            len(account_manager.get_exceptions()) == 1
261	        ), "There are 0 or >1 exceptions for logout call with no account in cache"
262	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:262:8
261	        ), "There are 0 or >1 exceptions for logout call with no account in cache"
262	        assert (
263	            exc.response is not None
264	        ), "Response is null for logout call with no account in cache"
265	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:265:8
264	        ), "Response is null for logout call with no account in cache"
265	        assert (
266	            exc.response.body is None
267	        ), "Response body is not null for logout call with no account in cache"
268	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:268:8
267	        ), "Response body is not null for logout call with no account in cache"
268	        assert (
269	            exc.response.code == OperationResponse.NOT_LOGGED
270	        ), "Response code is not NOT LOGGED for logout call with no account in cache"
271	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:282:8
281	        exc = excinfo.value
282	        assert (
283	            exc is not None
284	        ), "Exception is null after account manager init with first null argument"
285	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:285:8
284	        ), "Exception is null after account manager init with first null argument"
285	        assert (
286	            exc.response is not None
287	        ), "Exception response is null after account manager init with first null argument"
288	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:288:8
287	        ), "Exception response is null after account manager init with first null argument"
288	        assert (
289	            exc.response.code == OperationResponse.NULL_ARGUMENT
290	        ), "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
291	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:291:8
290	        ), "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
291	        assert (
292	            exc.response.body is None
293	        ), "Exception response body is not null after account manager init with first null argument"
294	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:302:8
301	        exc = excinfo.value
302	        assert (
303	            exc is not None
304	        ), "Exception is null after account manager init with second null argument"
305	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:305:8
304	        ), "Exception is null after account manager init with second null argument"
305	        assert (
306	            exc.response is not None
307	        ), "Exception response is null after account manager init with second null argument"
308	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:308:8
307	        ), "Exception response is null after account manager init with second null argument"
308	        assert (
309	            exc.response.code == OperationResponse.NULL_ARGUMENT
310	        ), "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
311	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:311:8
310	        ), "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
311	        assert (
312	            exc.response.body is None
313	        ), "Exception response body is not null after account manager init with second null argument"
314	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:322:8
321	        exc = excinfo.value
322	        assert (
323	            exc is not None
324	        ), "Exception is null after account manager init with both null arguments"
325	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:325:8
324	        ), "Exception is null after account manager init with both null arguments"
325	        assert (
326	            exc.response is not None
327	        ), "Exception response is null after account manager init with both null arguments"
328	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:328:8
327	        ), "Exception response is null after account manager init with both null arguments"
328	        assert (
329	            exc.response.code == OperationResponse.NULL_ARGUMENT
330	        ), "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
331	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:331:8
330	        ), "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
331	        assert (
332	            exc.response.body is None
333	        ), "Exception response body is not null after account manager init with both null arguments"
334	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:348:8
347	        # Assert
348	        assert (
349	            account is None
350	        ), "Account is not null after login call with first null argument"
351	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:351:8
350	        ), "Account is not null after login call with first null argument"
351	        assert (
352	            len(exceptions) == 1
353	        ), "There are 0 or >1 exceptions after login call with first null argument"
354	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:354:8
353	        ), "There are 0 or >1 exceptions after login call with first null argument"
354	        assert (
355	            exc.response is not None
356	        ), "Exception response is null after login call with first null argument"
357	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:357:8
356	        ), "Exception response is null after login call with first null argument"
357	        assert (
358	            exc.response.code == OperationResponse.NULL_ARGUMENT
359	        ), "Exception response code is not NULL ARGUMENT after login call with first null argument"
360	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:360:8
359	        ), "Exception response code is not NULL ARGUMENT after login call with first null argument"
360	        assert (
361	            exc.response.body is None
362	        ), "Exception response body is not null after login call with first null argument"
363	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:374:8
373	        # assert
374	        assert (
375	            account is None
376	        ), "Account is not null after login call with second null argument"
377	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:377:8
376	        ), "Account is not null after login call with second null argument"
377	        assert (
378	            len(exceptions) == 1
379	        ), "There are 0 or >1 exceptions after login call with second null argument"
380	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:380:8
379	        ), "There are 0 or >1 exceptions after login call with second null argument"
380	        assert (
381	            exc.response is not None
382	        ), "Exception response is null after login call with second null argument"
383	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:383:8
382	        ), "Exception response is null after login call with second null argument"
383	        assert (
384	            exc.response.code == OperationResponse.NULL_ARGUMENT
385	        ), "Exception response code is not NULL ARGUMENT after login call with second null argument"
386	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:386:8
385	        ), "Exception response code is not NULL ARGUMENT after login call with second null argument"
386	        assert (
387	            exc.response.body is None
388	        ), "Exception response body is not null after login call with second null argument"
389	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:400:8
399	        # assert
400	        assert (
401	            not logout_result
402	        ), "Logout result is true after logout call with null argument"
403	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:403:8
402	        ), "Logout result is true after logout call with null argument"
403	        assert (
404	            len(exceptions) == 1
405	        ), "There are 0 or >1 exceptions after logout call with null argument"
406	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:406:8
405	        ), "There are 0 or >1 exceptions after logout call with null argument"
406	        assert (
407	            exc.response is not None
408	        ), "Exception response is null after logout call with null argument"
409	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:409:8
408	        ), "Exception response is null after logout call with null argument"
409	        assert (
410	            exc.response.code == OperationResponse.NULL_ARGUMENT
411	        ), "Exception response code is not NULL ARGUMENT after logout call with null argument"
412	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:412:8
411	        ), "Exception response code is not NULL ARGUMENT after logout call with null argument"
412	        assert (
413	            exc.response.body is None
414	        ), "Exception response body is not null after logout call with null argument"
415	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:419:27
418	        correct_login = "user"
419	        correct_password = "somePassword"
420	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:443:8
442	        # assert
443	        assert (
444	            not logout_result
445	        ), "logout result is true for logout call with server answer INCORRECT SESSION"
446	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:446:8
445	        ), "logout result is true for logout call with server answer INCORRECT SESSION"
446	        assert (
447	            len(exceptions) == 1
448	        ), "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
449	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:449:8
448	        ), "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
449	        assert (
450	            exc.response is not None
451	        ), "Exception response is null for logout call with server answer INCORRECT SESSION"
452	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:452:8
451	        ), "Exception response is null for logout call with server answer INCORRECT SESSION"
452	        assert (
453	            exc.response.code == OperationResponse.INCORRECT_SESSION
454	        ), "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
455	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountManagerAuth.py:455:8
454	        ), "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
455	        assert (
456	            exc.response.body is None
457	        ), "Exception response body is not null for logout call with server answer INCORRECT SESSION"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:27:8
26	        # assert
27	        assert (
28	            response is not None
29	        ), "Deposit function return is null for connection error"
30	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:30:8
29	        ), "Deposit function return is null for connection error"
30	        assert (
31	            response.code == OperationResponse.CONNECTION_ERROR
32	        ), "Error code incorrect during deposit"
33	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:33:8
32	        ), "Error code incorrect during deposit"
33	        assert (
34	            response.body is None
35	        ), "Body should be null for connection error"
36	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:59:8
58	        # assert
59	        assert response is not None, "Response is null for correct deposit"
60	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:60:8
59	        assert response is not None, "Response is null for correct deposit"
60	        assert (
61	            response.code == OperationResponse.SUCCEED
62	        ), "Response code is not succeed for correct deposit"
63	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:63:8
62	        ), "Response code is not succeed for correct deposit"
63	        assert (
64	            response.body is not None
65	        ), "Response data field is null for correct deposit"
66	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:66:8
65	        ), "Response data field is null for correct deposit"
66	        assert isinstance(
67	            response.body, float
68	        ), "Response data field value has incorrect type for correct deposit"
69	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:69:8
68	        ), "Response data field value has incorrect type for correct deposit"
69	        assert math.isclose(
70	            response.body, delta_correct, rel_tol=1e-3
71	        ), "Returned balance after correct deposit is not equal to value added by deposit"
72	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:103:8
102	        code_message = OperationResponse.code_to_error_message(exception_code)
103	        assert (
104	            response is not None
105	        ), f"Response is null on deposit with system code({code_message})"
106	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:106:8
105	        ), f"Response is null on deposit with system code({code_message})"
106	        assert (
107	            response.code == exception_code
108	        ), f"Response return value is not expected system code for incorrect deposit ({code_message})"
109	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:109:8
108	        ), f"Response return value is not expected system code for incorrect deposit ({code_message})"
109	        assert (
110	            response.body is None
111	        ), f"Reponse data field is not null for server code where it needs to be so({code_message})"
112	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:125:8
124	        # assert
125	        assert (
126	            response is not None
127	        ), "Response is not null for withdraw on not connected account"
128	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:128:8
127	        ), "Response is not null for withdraw on not connected account"
128	        assert (
129	            response.code == OperationResponse.CONNECTION_ERROR
130	        ), "Response code is not connection error for not connected account and withdraw call"
131	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:131:8
130	        ), "Response code is not connection error for not connected account and withdraw call"
131	        assert (
132	            response.body is None
133	        ), "Response code is not null for withdraw on not connected account"
134	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:156:8
155	        # Assert
156	        assert (
157	            response is not None
158	        ), "Response is null for too-much call on withdraw"
159	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:159:8
158	        ), "Response is null for too-much call on withdraw"
159	        assert (
160	            response.code == OperationResponse.NO_MONEY
161	        ), "Response code is not NO_MONEY for too-much withdraw call"
162	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:162:8
161	        ), "Response code is not NO_MONEY for too-much withdraw call"
162	        assert math.isclose(
163	            response.body, init_balance, rel_tol=1e-3
164	        ), "Response data is not a start balance for NO_MONEY on too-much withdraw"
165	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:195:8
194	        # assert
195	        assert response is not None, "Response is null for correct withdraw"
196	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:196:8
195	        assert response is not None, "Response is null for correct withdraw"
196	        assert (
197	            response.code == OperationResponse.SUCCEED
198	        ), "Response code is not Succeed for correct withdraw"
199	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:199:8
198	        ), "Response code is not Succeed for correct withdraw"
199	        assert (
200	            response.body is not None
201	        ), "Response data is null when it needs to be not-null for correct withdraw"
202	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:202:8
201	        ), "Response data is null when it needs to be not-null for correct withdraw"
202	        assert isinstance(
203	            response.body, float
204	        ), "Response data type is not Double as expected for correct withdraw"
205	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:205:8
204	        ), "Response data type is not Double as expected for correct withdraw"
205	        assert math.isclose(
206	            response.body,
207	            delta_correct_deposit - delta_correct_withdraw,
208	            rel_tol=1e-3,
209	        ), "Withdraw result is not equal to deposit-withdraw for correct withdraw"
210	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:240:8
239	        # assert
240	        assert (
241	            response is not None
242	        ), f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
243	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:243:8
242	        ), f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
243	        assert (
244	            response.code == exception_code
245	        ), f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
246	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:246:8
245	        ), f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
246	        assert (
247	            response.body is None
248	        ), f"Withdraw result body not null for server code {OperationResponse.code_to_error_message(exception_code)}"
249	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:261:8
260	        # assert
261	        assert (
262	            response is not None
263	        ), "Response is null for getBalance on not connected account"
264	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:264:8
263	        ), "Response is null for getBalance on not connected account"
264	        assert (
265	            response.code == OperationResponse.CONNECTION_ERROR
266	        ), f"Expected CONNECTION_ERROR but got Connection error in getBalance test"
267	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:267:8
266	        ), f"Expected CONNECTION_ERROR but got Connection error in getBalance test"
267	        assert (
268	            response.body is None
269	        ), "Response data body should be None when no dataSource initialized"
270	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:290:8
289	
290	        assert response is not None, "Response is null for correct getBalance"
291	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:291:8
290	        assert response is not None, "Response is null for correct getBalance"
291	        assert (
292	            response.code == OperationResponse.SUCCEED
293	        ), "Response code is not succeed for correct getBalance"
294	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:294:8
293	        ), "Response code is not succeed for correct getBalance"
294	        assert (
295	            response.body is not None
296	        ), "Response data is null where it needs to be not null for correct getBalance"
297	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:297:8
296	        ), "Response data is null where it needs to be not null for correct getBalance"
297	        assert isinstance(
298	            response.body, float
299	        ), "Response data have incorrect type for correct getBalance"
300	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:300:8
299	        ), "Response data have incorrect type for correct getBalance"
300	        assert math.isclose(
301	            response.body, init_balance, rel_tol=1e-3
302	        ), "Response data is not equal to balance according to correct getBalance"
303	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:332:8
331	        # assert
332	        assert (
333	            response is not None
334	        ), f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
335	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:335:8
334	        ), f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
335	        assert (
336	            response.code == exception_code
337	        ), f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
338	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:338:8
337	        ), f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
338	        assert (
339	            response.body is None
340	        ), f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
341	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessAccountModuleData.py:350:8
349	        # assert
350	        assert (
351	            correct_login == account.get_login()
352	        ), "account login is not equal to passed throw constructor"

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:20:27
19	        correct_login = "someLogin"
20	        correct_password = "somePassword"
21	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:35:8
34	        # assert
35	        assert account is not None, "Account is null after succeed login"
36	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:36:8
35	        assert account is not None, "Account is null after succeed login"
36	        assert (
37	            account.active_session == session_id
38	        ), "Active session incorrect after correct login"
39	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:51:27
50	        correct_login = "someLogin"
51	        correct_password = "somePassword"
52	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:69:8
68	        # assert
69	        assert (
70	            excinfo.value.response.code == exception_code
71	        ), "Exception code is not relevant to server answer"
72	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:76:27
75	        correct_login = "someLogin"
76	        correct_password = "somePassword"
77	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:99:8
98	        # assert
99	        assert (
100	            a is not None
101	        ), "Login - logout - login sequence needs to be succeed but it is not"
102	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:106:27
105	        correct_login = "someLogin"
106	        correct_password = "somePassword"
107	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:129:8
128	        exc = excinfo.value
129	        assert (
130	            exc.response.code == OperationResponse.ALREADY_LOGGED
131	        ), "Logout failed after succeed local login"
132	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:137:27
136	        correct_login = "someLogin"
137	        correct_password = "somePassword"
138	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:159:8
158	        # assert
159	        assert (
160	            exc is not None
161	        ), "server returned not logged logout is not resulted by non-empty exeption"
162	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:162:8
161	        ), "server returned not logged logout is not resulted by non-empty exeption"
162	        assert (
163	            exc.response is not None
164	        ), "server returned not logged logout causes null response"
165	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:165:8
164	        ), "server returned not logged logout causes null response"
165	        assert (
166	            exc.response.code == OperationResponse.NOT_LOGGED
167	        ), "server returned not logged logout causes non NOT LOGGER return code"
168	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:184:8
183	        exc = exc_info.value
184	        assert (
185	            exc is not None
186	        ), "not logged logout is not resulted by non-empty exeption"
187	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:187:8
186	        ), "not logged logout is not resulted by non-empty exeption"
187	        assert (
188	            exc.response is not None
189	        ), "not logged logout causes null response"
190	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:190:8
189	        ), "not logged logout causes null response"
190	        assert (
191	            exc.response.code == OperationResponse.NOT_LOGGED
192	        ), "not logged logout causes non NOT LOGGER return code"
193	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:197:27
196	        correct_login = "someLogin"
197	        correct_password = "somePassword"
198	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:216:8
215	        # assert
216	        assert result is True, "Logout not succeed but it tends to be so"
217	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:228:27
227	        correct_login = "someLogin"
228	        correct_password = "somePassword"
229	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:251:8
250	        exc = exc_info.value
251	        assert (
252	            exc.response is not None
253	        ), "Exception responce object is null after incorrect login"
254	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:254:8
253	        ), "Exception responce object is null after incorrect login"
254	        assert (
255	            exc.response.code == exception_code
256	        ), "Exception code is not relevant to server answer"
257	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:261:27
260	        correct_login = "someLogin"
261	        correct_password = "somePassword"
262	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:285:8
284	        # assert
285	        assert (
286	            exc is not None
287	        ), "second attempt logout is not resulted by non-empty exeption"
288	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:288:8
287	        ), "second attempt logout is not resulted by non-empty exeption"
288	        assert (
289	            exc.response is not None
290	        ), "second attempt logout causes null response"
291	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationAuth.py:291:8
290	        ), "second attempt logout causes null response"
291	        assert (
292	            exc.response.code == OperationResponse.NOT_LOGGED
293	        ), "second attempt logout causes non NOT LOGGER return code"

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:19:27
18	        correct_login = "someLogin"
19	        correct_password = "somePassword"
20	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:41:8
40	        # assert (сохраняем оригинальный текст)
41	        assert (
42	            start_balance == ret_balance
43	        ), "Start balance not equal to expected one"
44	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:48:27
47	        correct_login = "someLogin"
48	        correct_password = "somePassword"
49	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:78:8
77	        # assert (сохраняем оригинальный текст)
78	        assert (
79	            exc.response is not None
80	        ), "Exception responce is null during incorrect getBalance"
81	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:81:8
80	        ), "Exception responce is null during incorrect getBalance"
81	        assert (
82	            exc.response.code == OperationResponse.NOT_LOGGED
83	        ), "Exception code is not relevant to server answer during incorrect getBalance"
84	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:96:27
95	        correct_login = "someLogin"
96	        correct_password = "somePassword"
97	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:125:8
124	        )  # сохраняем оригинальное имя метода codeToErrorMessage как есть
125	        assert (
126	            exc.response is not None
127	        ), f"Exception responce is null during exceptio({error_message}) on getBalance"
128	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:128:8
127	        ), f"Exception responce is null during exceptio({error_message}) on getBalance"
128	        assert (
129	            exc.response.code == exception_code
130	        ), f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"
131	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:135:27
134	        correct_login = "someLogin"
135	        correct_password = "somePassword"
136	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:155:8
154	        # assert
155	        assert (
156	            ret_balance == delta_correct_deposit
157	        ), "returned balance after correct deposit not equal to expected one"
158	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:162:27
161	        correct_login = "someLogin"
162	        correct_password = "somePassword"
163	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:186:8
185	        # assert
186	        assert (
187	            ret_balance == delta_correct_deposit
188	        ), "getBalance after correct deposit not equal to expected one"
189	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:193:27
192	        correct_login = "someLogin"
193	        correct_password = "somePassword"
194	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:224:8
223	        # assert
224	        assert (
225	            exc.response is not None
226	        ), "Exception responce is null for exception on incorrect deposit"
227	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:227:8
226	        ), "Exception responce is null for exception on incorrect deposit"
227	        assert (
228	            exc.response.code == OperationResponse.NOT_LOGGED
229	        ), "Exception code is not relevant to server answer for exception on incorrect deposit"
230	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:234:27
233	        correct_login = "someLogin"
234	        correct_password = "somePassword"
235	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:272:8
271	        # assert
272	        assert (
273	            start_balance == balance_after
274	        ), "After not logged deposit balance was changed"
275	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:287:27
286	        correct_login = "someLogin"
287	        correct_password = "somePassword"
288	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:311:8
310	        # assert
311	        assert (
312	            exception_code == exc.response.code
313	        ), "Exception code is not relevant to server answer"
314	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:326:27
325	        correct_login = "someLogin"
326	        correct_password = "somePassword"
327	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:360:8
359	        # assert
360	        assert (
361	            start_balance == balance_after_deposit
362	        ), "After unsucceed not logged deposit balance was changed"
363	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:367:27
366	        correct_login = "someLogin"
367	        correct_password = "somePassword"
368	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:390:8
389	        # assert
390	        assert (
391	            exception.response is not None
392	        ), "Response is null for no-money call of withdraw"
393	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:393:8
392	        ), "Response is null for no-money call of withdraw"
393	        assert (
394	            exception.response.code == OperationResponse.NO_MONEY
395	        ), "Return code is not NO MONEY for no-money call of withdraw"
396	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:396:8
395	        ), "Return code is not NO MONEY for no-money call of withdraw"
396	        assert (
397	            exception.response.body == initial_balance
398	        ), "Response body does not contain initial balance for no-money call of withdraw"
399	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:403:27
402	        correct_login = "someLogin"
403	        correct_password = "somePassword"
404	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:428:8
427	        # assert
428	        assert (
429	            actual_balance == deposit_amount - withdraw_amount
430	        ), "Incorrect balance after successful withdraw"
431	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:435:27
434	        correct_login = "someLogin"
435	        correct_password = "somePassword"
436	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:465:8
464	        # assert (сохранён оригинальный assert-текст)
465	        assert ret_balance == (
466	            delta_deposit - delta_withdraw
467	        ), "getBalance after correct withdraw not equal to expected one"
468	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:472:27
471	        correct_login = "someLogin"
472	        correct_password = "somePassword"
473	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:500:8
499	        # assert
500	        assert (
501	            exc.response is not None
502	        ), 'Exception responce is null after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
503	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:503:8
502	        ), 'Exception responce is null after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
503	        assert (
504	            exc.response.code == OperationResponse.NOT_LOGGED
505	        ), 'Exception code is not relevant to server answer after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
506	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:510:27
509	        correct_login = "someLogin"
510	        correct_password = "somePassword"
511	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:546:8
545	        # assert
546	        assert (
547	            balance_after == start_balance
548	        ), "After not logged withdraw balance was changed"
549	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:561:27
560	        correct_login = "someLogin"
561	        correct_password = "somePassword"
562	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:586:8
585	        # assert
586	        assert (
587	            exc.response is not None
588	        ), f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
589	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:589:8
588	        ), f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
589	        assert (
590	            exc.response.code == exception_code
591	        ), f"Exception code is not relevant to server answer for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
592	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b105_hardcoded_password_string.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:604:27
603	        correct_login = "someLogin"
604	        correct_password = "somePassword"
605	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
   Location: tests\ru\hse\client\TestServerlessClientIntegrationData.py:638:8
637	        # assert
638	        assert (
639	            balance_after_withdraw == start_balance
640	        ), "After not logged withdraw the balance was changed"

--------------------------------------------------

Code scanned:
	Total lines of code: 1375
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 188
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 32
		High: 156
Files skipped (0):
~~~

Код возврата `1`.
