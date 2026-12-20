"""SP-W1-013: DB credentials from SSM Parameter Store. boto3 is always mocked."""
import json
import traceback
from unittest.mock import patch

import pytest
from botocore.exceptions import ClientError

import aws_param_store
import config
import location

PARAM = "/test/spatial/db"
SENTINEL = "sentinel-secret-xyz"
VALUE = {
    "HOST": "db.example.test",
    "PORT": 5432,
    "USERNAME": "spatial",
    "PASSWORD": SENTINEL,
    "DATABASE NAME": "saayam",
    "SSL": "require",
}
EXPECTED = {
    "host": "db.example.test",
    "port": "5432",
    "user": "spatial",
    "password": SENTINEL,
    "dbname": "saayam",
    "sslmode": "require",
}


@pytest.fixture(autouse=True)
def clean_state(monkeypatch):
    aws_param_store._CACHE.clear()
    monkeypatch.delenv("PARAM_STORE_PARAM_NAME", raising=False)
    monkeypatch.setenv("AWS_REGION", "us-east-1")
    yield
    aws_param_store._CACHE.clear()


@pytest.fixture
def ssm():
    with patch("aws_param_store.boto3.client") as client:
        get_parameter = client.return_value.get_parameter
        get_parameter.return_value = {"Parameter": {"Value": json.dumps(VALUE)}}
        yield client


def _set_value(ssm, raw):
    ssm.return_value.get_parameter.return_value = {"Parameter": {"Value": raw}}


def test_env_vars_are_used_and_ssm_untouched_by_default(monkeypatch, ssm):
    for key, value in {
        "DB_HOST": "h", "DB_PORT": "6000", "DB_NAME": "n",
        "DB_USER": "u", "DB_PASSWORD": "p",
    }.items():
        monkeypatch.setenv(key, value)

    assert config.get_db_config() == {
        "host": "h", "port": "6000", "dbname": "n", "user": "u", "password": "p",
    }
    ssm.assert_not_called()


def test_parameter_name_switches_to_ssm(monkeypatch, ssm):
    monkeypatch.setenv("PARAM_STORE_PARAM_NAME", PARAM)

    assert config.get_db_config() == EXPECTED
    assert ssm.call_args.args == ("ssm",)
    assert ssm.call_args.kwargs["region_name"] == "us-east-1"
    ssm.return_value.get_parameter.assert_called_once_with(
        Name=PARAM, WithDecryption=True
    )


def test_get_db_connection_passes_ssm_config_to_psycopg2(monkeypatch, ssm):
    monkeypatch.setenv("PARAM_STORE_PARAM_NAME", PARAM)

    with patch("location.psycopg2.connect") as connect:
        location.get_db_connection()

    connect.assert_called_once_with(**EXPECTED)


def test_successful_lookup_is_cached_and_cache_cannot_be_mutated(ssm):
    first = aws_param_store.load_db_config(PARAM)
    first["password"] = "changed"

    assert aws_param_store.load_db_config(PARAM) == EXPECTED
    assert ssm.return_value.get_parameter.call_count == 1


def test_access_denied_propagates_without_fallback_and_is_retried(monkeypatch, ssm):
    monkeypatch.setenv("PARAM_STORE_PARAM_NAME", PARAM)
    monkeypatch.setenv("DB_PASSWORD", "env-password")
    get_parameter = ssm.return_value.get_parameter
    get_parameter.side_effect = ClientError(
        {"Error": {"Code": "AccessDeniedException", "Message": "denied"}},
        "GetParameter",
    )

    for _ in range(2):
        with pytest.raises(ClientError):
            config.get_db_config()

    assert get_parameter.call_count == 2


@pytest.mark.parametrize("field", ["HOST", "USERNAME", "PASSWORD", "DATABASE NAME"])
@pytest.mark.parametrize("empty", [None, ""])
def test_missing_required_field_is_rejected(ssm, field, empty):
    _set_value(ssm, json.dumps({**VALUE, field: empty}))

    with pytest.raises(RuntimeError, match="Missing required DB config values"):
        aws_param_store.load_db_config(PARAM)

    assert aws_param_store._CACHE == {}


def test_port_and_ssl_are_optional(ssm):
    _set_value(ssm, json.dumps({k: v for k, v in VALUE.items() if k not in ("PORT", "SSL")}))

    assert set(aws_param_store.load_db_config(PARAM)) == {"host", "user", "password", "dbname"}


@pytest.mark.parametrize("raw", [
    f"PASSWORD={SENTINEL}",
    json.dumps([SENTINEL]),
    json.dumps({"PASSWORD": SENTINEL}),
])
def test_bad_values_do_not_leak_into_errors_or_output(ssm, capsys, raw):
    _set_value(ssm, raw)

    with pytest.raises((ValueError, RuntimeError)) as excinfo:
        aws_param_store.load_db_config(PARAM)

    rendered = "".join(traceback.format_exception(
        excinfo.type, excinfo.value, excinfo.tb
    ))
    assert SENTINEL not in rendered
    assert SENTINEL not in str(excinfo.value)
    captured = capsys.readouterr()
    assert SENTINEL not in captured.out + captured.err


def test_successful_load_and_connect_print_nothing_secret(monkeypatch, ssm, capsys, caplog):
    monkeypatch.setenv("PARAM_STORE_PARAM_NAME", PARAM)
    caplog.set_level("DEBUG")

    with patch("location.psycopg2.connect"):
        location.get_db_connection()

    captured = capsys.readouterr()
    assert SENTINEL not in captured.out + captured.err + caplog.text
