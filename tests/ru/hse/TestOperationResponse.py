import pytest

from ru.hse.OperationResponse import OperationResponse


@pytest.mark.parametrize("body", [3.25, {"values": [1, 2]}, "text|with|pipes"])
def test_response_body_round_trip(body):
    response = OperationResponse(OperationResponse.SUCCEED, body)

    decoded = OperationResponse.from_string(response.to_result_string())

    assert decoded.code == response.code
    assert decoded.body == body


def test_malformed_encoded_body_is_undefined_error():
    response = OperationResponse.from_string("0|2|!!!")

    assert response.code == OperationResponse.UNDEFINED_ERROR
    assert response.body == "2|!!!"
