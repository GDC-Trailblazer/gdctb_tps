"""
This module provides errors/exceptions and warnings of general use.

Exceptions that are specific to a given package should **not** be here,
but rather in the particular package.

This code is based on that provided by SunPy see
    licenses/SUNPY.rst
"""

import warnings

__all__ = [
    "tpsDeprecationWarning",
    "tpsPendingDeprecationWarning",
    "tpsUserWarning",
    "tpsWarning",
    "warn_deprecated",
    "warn_user",
]


class tpsWarning(Warning):
    """
    The base warning class from which all GDCTB TPS warnings should inherit.

    Any warning inheriting from this class is handled by the GDCTB TPS
    logger. This warning should not be issued in normal code. Use
    "tpsUserWarning" instead or a specific sub-class.
    """


class tpsUserWarning(UserWarning, tpsWarning):
    """
    The primary warning class for GDCTB TPS.

    Use this if you do not need a specific type of warning.
    """


class tpsDeprecationWarning(FutureWarning, tpsWarning):
    """
    A warning class to indicate a deprecated feature.
    """


class tpsPendingDeprecationWarning(PendingDeprecationWarning, tpsWarning):
    """
    A warning class to indicate a soon-to-be deprecated feature.
    """


def warn_user(msg, stacklevel=1):
    """
    Raise a `tpsUserWarning`.

    Parameters
    ----------
    msg : str
        Warning message.
    stacklevel : int
        This is interpreted relative to the call to this function,
        e.g. ``stacklevel=1`` (the default) sets the stack level in the
        code that calls this function.
    """
    warnings.warn(msg, tpsUserWarning, stacklevel + 1)


def warn_deprecated(msg, stacklevel=1):
    """
    Raise a `tpsDeprecationWarning`.

    Parameters
    ----------
    msg : str
        Warning message.
    stacklevel : int
        This is interpreted relative to the call to this function,
        e.g. ``stacklevel=1`` (the default) sets the stack level in the
        code that calls this function.
    """
    warnings.warn(msg, tpsDeprecationWarning, stacklevel + 1)
