import urllib.error
from email.message import Message

from everything_is_tokens.collect.web import retry_after, transient


def http_error(code: int, **headers: str) -> urllib.error.HTTPError:
    message = Message()
    for name, value in headers.items():
        message[name.replace("_", "-")] = value
    return urllib.error.HTTPError("https://example.org", code, "", message, None)


def test_only_transient_errors_are_retried() -> None:
    assert transient(http_error(503))
    assert transient(http_error(429))
    assert not transient(http_error(404))
    assert transient(TimeoutError())
    assert not transient(ValueError("https only"))


def test_a_rate_limited_server_is_given_the_wait_it_asks_for() -> None:
    assert retry_after(http_error(429, Retry_After="90")) == 90  # noqa: PLR2004 -- the header's value
    assert retry_after(http_error(503)) == 0
    assert retry_after(None) == 0
