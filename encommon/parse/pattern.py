"""
Functions and routines associated with Enasis Network Common Library.

This file is part of Enasis Network software eco-system. Distribution
is permitted, for more information consult the project license file.
"""



from re import compile
from re import match as re_match
from uuid import UUID

from ..types.empty import Empty
from ..types.empty import EmptyType
from ..types.strings import strplwr



VALID_HEX = compile(
    r'^[a-fA-F\d]+$')

VALID_UUID = compile(
    '^[0-9a-fA-F]{8}-'
    '([0-9a-fA-F]{4}-){3}'
    '[0-9a-fA-F]{12}$')



def isvalid_hex(
    value: str | None,
) -> bool:
    """
    Return the boolean indicating whether the value is valid.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       It indicates when the related get function will work.

    :param value: Value that will be validated by function.
    :returns: Boolean indicating whether the value is valid.
    """

    returned = get_hex_str(
        value, False)

    return returned is not Empty



def isvalid_uuid(
    value: str | UUID | None,
) -> bool:
    """
    Return the boolean indicating whether the value is valid.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       It indicates when the related get function will work.

    :param value: Value that will be validated by function.
    :returns: Boolean indicating whether the value is valid.
    """

    returned = get_uuid_str(
        value, False)

    return returned is not Empty



def get_hex_str(
    value: str | None,
    raises: bool = True,
) -> str | EmptyType:
    """
    Return the processed normalized value from the provided.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Returns empty when invalid and not raising exception.

    :param value: Value that will be processed by function.
    :param raises: Raise exception when value is not valid.
    :returns: Processed normalized value from the provided.
    """

    assert isinstance(raises, bool)

    if not isinstance(value, str):

        if raises is True:
            raise ValueError('value')

        return Empty


    value = strplwr(value)

    match = re_match(
        VALID_HEX, value)

    if match is None:

        if raises is True:
            raise ValueError('value')

        return Empty

    return value



def get_uuid_str(
    value: str | UUID | None,
    raises: bool = True,
) -> str | EmptyType:
    """
    Return the processed normalized value from the provided.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Returns empty when invalid and not raising exception.

    :param value: Value that will be processed by function.
    :param raises: Raise exception when value is not valid.
    :returns: Processed normalized value from the provided.
    """

    assert isinstance(raises, bool)

    if isinstance(value, UUID):
        value = str(value)

    if not isinstance(value, str):

        if raises is True:
            raise ValueError('value')

        return Empty


    value = strplwr(value)

    match = re_match(
        VALID_UUID, value)

    if match is None:

        if raises is True:
            raise ValueError('value')

        return Empty

    return value
