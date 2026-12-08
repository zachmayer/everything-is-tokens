"""Web pages over https, retried while a server is busy."""

import urllib.error
import urllib.request

from tenacity import RetryCallState, retry, retry_if_exception, stop_after_attempt, wait_exponential

USER_AGENT = "everything-is-tokens/0.1 (research benchmark; fetches each page once)"


def transient(error: BaseException) -> bool:
    """Worth retrying: a timeout, a dropped connection, rate limiting or a server error, not a 404."""
    if isinstance(error, urllib.error.HTTPError):
        return error.code == 429 or error.code >= 500  # noqa: PLR2004 -- HTTP status codes
    return isinstance(error, urllib.error.URLError | TimeoutError | ConnectionError)


def retry_after(error: BaseException | None) -> float:
    """The seconds a rate-limited server asks to wait (its Retry-After header), or 0."""
    if isinstance(error, urllib.error.HTTPError) and error.headers is not None:
        after = error.headers.get("Retry-After", "")
        return float(after) if after.isdigit() else 0.0
    return 0.0


def backoff(state: RetryCallState) -> float:
    """Exponential, from 2 s to 2 minutes, or longer if the server asks for longer."""
    error = state.outcome.exception() if state.outcome else None
    return max(wait_exponential(min=2, max=120)(state), retry_after(error))


@retry(retry=retry_if_exception(transient), stop=stop_after_attempt(8), wait=backoff, reraise=True)
def get(url: str) -> bytes:
    if not url.startswith("https://"):
        msg = f"https only: {url}"
        raise ValueError(msg)
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})  # noqa: S310 -- https checked above
    with urllib.request.urlopen(request, timeout=60) as response:  # noqa: S310 -- https checked above
        return response.read()
