import datetime
import functools

def track_access(func):
    """Decorator to log method calls with timestamp and arguments."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        timestamp = datetime.datetime.now().isoformat()
        method_name = func.__name__
        # args[0] is self, so log args[1:]
        print(f"Method '{method_name}' called with args {args[1:]} "
              f"and kwargs {kwargs} at {timestamp}")
        return func(*args, **kwargs)
    return wrapper

def permission_check(required_role):
    """Closure to create a decorator for role-based access control."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            user_role = kwargs.get('user_role')
            if user_role != required_role:
                raise PermissionError(f"Access denied: Requires '{required_role}' role.")
            # Remove user_role from kwargs to avoid passing to func if not expected
            kwargs.pop('user_role', None)
            return func(*args, **kwargs)
        return wrapper
    return decorator