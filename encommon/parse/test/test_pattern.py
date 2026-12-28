"""
Functions and routines associated with Enasis Network Common Library.

This file is part of Enasis Network software eco-system. Distribution
is permitted, for more information consult the project license file.
"""



from uuid import uuid4

from pytest import raises

from ..pattern import get_hex_str
from ..pattern import get_uuid_str
from ..pattern import isvalid_hex
from ..pattern import isvalid_uuid
from ...types.empty import Empty



def test_isvalid_hex() -> None:
    """
    Perform various tests associated with relevant routines.
    """

    notone = 'notahex'
    string = 'abc123f'

    assert not isvalid_hex(notone)
    assert isvalid_hex(string)



def test_isvalid_uuid() -> None:
    """
    Perform various tests associated with relevant routines.
    """

    notone = 'notauuid'
    isone = uuid4()
    string = str(isone)

    assert not isvalid_uuid(notone)
    assert isvalid_uuid(isone)
    assert isvalid_uuid(string)



def test_get_hex_str() -> None:
    """
    Perform various tests associated with relevant routines.
    """

    notone = 'notahex'
    string = ' ABC123F '

    assert get_hex_str(string) == 'abc123f'

    assert get_hex_str(
        notone, False) is Empty

    assert get_hex_str(
        None, False) is Empty

    with raises(ValueError):
        get_hex_str(notone)

    with raises(ValueError):
        get_hex_str(None)



def test_get_uuid_str() -> None:
    """
    Perform various tests associated with relevant routines.
    """

    notone = 'notauuid'
    isone = uuid4()
    string = str(isone).upper()

    assert get_uuid_str(
        isone) == str(isone)

    assert get_uuid_str(
        string) == str(isone)

    assert get_uuid_str(
        notone, False) is Empty

    assert get_uuid_str(
        None, False) is Empty

    with raises(ValueError):
        get_uuid_str(notone)

    with raises(ValueError):
        get_uuid_str(None)
