import logging
from typing import Any

import orchard.logging
import sentry_sdk
from {{new_application}}.settings import SENTRY_DSN, SENTRY_ENVIRONMENT


LOG = logging.getLogger(__name__)

sentry_sdk.init(dsn=SENTRY_DSN, environment=SENTRY_ENVIRONMENT)


def report_error(message: str, exc_info: Any) -> None:
    with sentry_sdk.push_scope() as sentry_scope:
        datadog_trace_url = orchard.logging.get_trace_url()
        if datadog_trace_url:
            sentry_scope.set_tag('datadog_trace_url', datadog_trace_url)

        LOG.exception(message, exc_info=exc_info)
        if exc_info:
            sentry_sdk.capture_exception(exc_info)
        else:
            sentry_sdk.capture_message(message)
