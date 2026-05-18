import inspect
import shlex
from functools import wraps

# Registry of all REPL commands
COMMANDS = {}

def repl_command(help_text=""):
    """Decorator that registers a function as a REPL command."""
    def decorator(func):
        sig = inspect.signature(func)
        params = sig.parameters

        @wraps(func)
        def wrapper(raw_args: str = ""):
            # Tokenize the raw input string
            tokens = shlex.split(raw_args)
            args, kwargs = [], {}

            # Walk the signature and coerce each token to the declared type
            for i, (name, param) in enumerate(params.items()):
                annotation = param.annotation
                coerce = annotation if annotation is not inspect.Parameter.empty else str

                if param.kind in (param.POSITIONAL_ONLY, param.POSITIONAL_OR_KEYWORD):
                    if i < len(tokens):
                        args.append(coerce(tokens[i]))
                    elif param.default is not inspect.Parameter.empty:
                        args.append(param.default)
                    else:
                        print(f"Error: missing required argument '{name}'")
                        return

                elif param.kind == param.VAR_POSITIONAL:          # *args
                    args.extend(coerce(t) for t in tokens[i:])
                    break

            return func(*args, **kwargs)

        # Store metadata for help / tab-completion
        COMMANDS[func.__name__] = {
            "fn":     wrapper,
            "sig":    sig,
            "help":   help_text or func.__doc__ or "",
        }
        return wrapper
    return decorator