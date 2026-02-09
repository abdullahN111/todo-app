import time
import functools
from typing import Callable, Any
import logging

logger = logging.getLogger(__name__)

def monitor_performance(operation_name: str = "operation"):
    """
    Decorator to monitor performance of authorization checks and other operations.

    Measures execution time and logs slow operations for monitoring.
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        async def wrapper(*args, **kwargs) -> Any:
            start_time = time.time()
            try:
                result = await func(*args, **kwargs)
                return result
            finally:
                end_time = time.time()
                execution_time = end_time - start_time

                # Log if operation took longer than 50ms (as specified in success criteria)
                if execution_time > 0.05:  # 50ms in seconds
                    logger.warning(
                        f"Slow {operation_name} detected: {execution_time:.3f}s "
                        f"for function {func.__name__}"
                    )

                logger.info(f"{operation_name} completed in {execution_time:.3f}s")

        return wrapper
    return decorator


# Performance monitoring for authorization checks
def monitor_auth_check(auth_func: Callable) -> Callable:
    """
    Specific decorator for monitoring authentication and authorization performance.
    """
    return monitor_performance("authorization_check")(auth_func)


# Performance metrics collection
class PerformanceMetrics:
    """
    Class to collect and report performance metrics for the application.
    """

    def __init__(self):
        self.metrics = {}

    def record_metric(self, metric_name: str, value: float):
        """Record a performance metric."""
        if metric_name not in self.metrics:
            self.metrics[metric_name] = []
        self.metrics[metric_name].append(value)

    def get_average(self, metric_name: str) -> float:
        """Get average value for a metric."""
        if metric_name in self.metrics and self.metrics[metric_name]:
            values = self.metrics[metric_name]
            return sum(values) / len(values)
        return 0.0

    def get_max(self, metric_name: str) -> float:
        """Get maximum value for a metric."""
        if metric_name in self.metrics and self.metrics[metric_name]:
            return max(self.metrics[metric_name])
        return 0.0

    def get_metrics_summary(self) -> dict:
        """Get a summary of all collected metrics."""
        summary = {}
        for metric_name, values in self.metrics.items():
            if values:
                summary[metric_name] = {
                    'average': self.get_average(metric_name),
                    'max': self.get_max(metric_name),
                    'count': len(values)
                }
        return summary


# Global performance metrics instance
perf_metrics = PerformanceMetrics()