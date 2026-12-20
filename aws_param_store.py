"""Load database credentials from AWS SSM Parameter Store.

Nothing in this module may log or put into an exception message the raw
parameter value or any field parsed from it.
"""
import json
import os
from typing import Dict, Optional

import boto3
from botocore.config import Config

# Keys of the JSON object stored in the parameter -> psycopg2.connect() arguments
_FIELD_MAP = {
    "HOST": "host",
    "PORT": "port",
    "USERNAME": "user",
    "PASSWORD": "password",
    "DATABASE NAME": "dbname",
    "SSL": "sslmode",
}
_REQUIRED = ("host", "dbname", "user", "password")

# Fail fast if SSM is unreachable, instead of using boto3's 60 second defaults.
_CLIENT_CONFIG = Config(connect_timeout=5, read_timeout=5, retries={"max_attempts": 2})

# Successful lookups only; lives as long as the process (warm Lambda container).
_CACHE: Dict[str, Dict[str, str]] = {}


def _parse_json_parameter_value(raw_value: str) -> Dict[str, str]:
    try:
        parsed = json.loads(raw_value)
    except ValueError:
        # "from None": JSONDecodeError keeps the whole raw value on the exception.
        raise ValueError("DB parameter value is not valid JSON") from None
    if not isinstance(parsed, dict):
        raise ValueError("DB parameter value must be a JSON object")

    return {
        target: str(parsed[source])
        for source, target in _FIELD_MAP.items()
        if parsed.get(source) is not None
    }


def load_db_config(name: str, region: Optional[str] = None) -> Dict[str, str]:
    """
    Return psycopg2 connection arguments from the SecureString parameter `name`.

    `region` defaults to the AWS_REGION environment variable.

    Raises:
        botocore exceptions: the parameter could not be read (e.g. IAM denied).
        ValueError: the value is not a JSON object.
        RuntimeError: a required field is missing or empty.
    """
    region = region or os.environ.get("AWS_REGION")
    cache_key = f"{region or ''}:{name}"
    if cache_key in _CACHE:
        return dict(_CACHE[cache_key])

    client = boto3.client("ssm", region_name=region, config=_CLIENT_CONFIG)
    response = client.get_parameter(Name=name, WithDecryption=True)
    db_config = _parse_json_parameter_value(response["Parameter"]["Value"])

    missing = [field for field in _REQUIRED if not db_config.get(field)]
    if missing:
        raise RuntimeError(f"Missing required DB config values: {', '.join(missing)}")

    _CACHE[cache_key] = db_config
    return dict(db_config)
