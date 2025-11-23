"""Module for testing Napoleon Google-style docstrings with autodoc_typehints."""


def func_google_style(param1: str, param2: int) -> str:
    """Function with Google-style docstring.

    Args:
        param1: First parameter.
        param2: Second parameter.

    Returns:
        The returned value.
    """
    return "result"


def func_google_without_param_description(param1: str, param2: int) -> str:
    """Function with Google-style docstring but no parameter descriptions.

    Returns:
        The returned value.
    """
    return "result"


def func_google_without_return_description(param1: str, param2: int) -> str:
    """Function with Google-style docstring but no return description.

    Args:
        param1: First parameter.
        param2: Second parameter.
    """
    return "result"
