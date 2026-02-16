from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
import functools
import logging

logger = logging.getLogger(__name__)

class CircuitBreakerOpen(Exception):
    pass

class Resilience:
    def __init__(self, max_failures: int = 3):
        self.failures = 0
        self.max_failures = max_failures

    def check(self):
        if self.failures >= self.max_failures:
            raise CircuitBreakerOpen(f"Circuit Breaker Open: {self.failures} failures.")

    def record_failure(self):
        self.failures += 1
        logger.warning(f"Failure recorded. Total: {self.failures}")

    def record_success(self):
        self.failures = 0

    def decorate(self, func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            self.check()
            try:
                result = func(*args, **kwargs)
                self.record_success()
                return result
            except Exception as e:
                self.record_failure()
                raise e
        return wrapper

# Decorator for transient errors
retry_transient = retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=4, max=10)
)
