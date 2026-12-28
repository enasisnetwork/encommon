"""
Functions and routines associated with Enasis Network Common Library.

This file is part of Enasis Network software eco-system. Distribution
is permitted, for more information consult the project license file.
"""



from datetime import UTC
from datetime import datetime

from pydantic import BaseModel
from pydantic import ValidationError

from pytest import mark
from pytest import raises

from ..common import PARSABLE
from ..common import STAMP_SIMPLE
from ..common import UNIXEPOCH
from ..common import UNIXHPOCH
from ..common import UNIXMPOCH
from ..time import Time
from ...types.classes import lattrs
from ...types.strings import inrepr
from ...types.strings import instr



_PYDHUM = Time('1/1/2000 12:00am')
_PYDSUB = '2000-01-01T00:00:00.000000+0000'



class _BaseModel(BaseModel):
    """
    Minimal model exercising the type within Pydantic schema.
    """

    time: Time



def test_Time() -> None:
    """
    Perform various tests associated with relevant routines.
    """

    time = Time(
        UNIXEPOCH,
        format=STAMP_SIMPLE)


    attrs = lattrs(time)

    assert attrs == [
        '_Time__source']


    assert inrepr(
        "Time('1970-01-01T00:00",
        time)

    assert isinstance(
        hash(time), int)

    assert instr(
        '1970-01-01T00:00:00.000',
        time)


    assert int(time) == 0
    assert float(time) == 0.0

    assert time + 1 == Time(1)
    assert time - 1 == Time(-1)

    assert time == Time(0)
    assert time != Time(-1)
    assert time != 'invalid'

    assert time > Time(-1)
    assert time >= Time(0)
    assert time < Time(1)
    assert time <= Time(0)


    assert time.source.year == 1970

    assert time.epoch == 0.0

    assert time.spoch == 0

    assert time.mpoch == 0.0

    assert str(time.time) == '00:00:00'

    assert time.simple == UNIXEPOCH

    assert time.subsec == UNIXMPOCH

    assert time.human == UNIXHPOCH

    assert time.elapsed >= 1672531200

    assert time.since >= 1672531200

    assert time.before == (
        '1969-12-31T23:59:59.999999Z')

    assert time.after == (
        '1970-01-01T00:00:00.000001Z')

    assert time.stamp() == UNIXMPOCH

    time = time.shift('+1y')
    assert time == '1971-01-01'

    time = time.shifz('UTC-1')
    assert time == (
        '12/31/1970 23:00 -0100')



def test_Time_tzname() -> None:
    """
    Perform various tests associated with relevant routines.
    """

    time1 = Time(
        '1970-01-01T00:00:00Z')

    time2 = time1.shifz(
        'US/Central')


    delta = time1 - time2

    assert -1 < delta < 1


    stamp1 = time1.stamp(
        tzname='US/Central')

    stamp2 = time2.stamp()

    assert stamp1 == stamp2



@mark.parametrize(
    'value',
    [_PYDHUM,
     _PYDSUB,
     '1/1/2000 12:00am',
     946684800,
     946684800.0,
     datetime(2000, 1, 1, tzinfo=UTC)])
def test_Time_pydantic_python(
    value: PARSABLE,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    """

    model = (
        _BaseModel
        .model_validate(
            {'time': value}))

    assert isinstance(
        model.time, Time)

    assert model.time == _PYDHUM

    dumped = (
        model
        .model_dump())

    assert dumped == {
        'time': _PYDSUB}

    jsoned = (
        model
        .model_dump_json())

    assert jsoned == (
        f'{{"time":"{_PYDSUB}"}}')



@mark.parametrize(
    'value',
    [f'"{_PYDSUB}"',
     '"1/1/2000 12:00am"',
     '946684800',
     '946684800.0',
     '"2000-01-01T00:00:00Z"'])
def test_Time_pydantic_json(
    value: str,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    """

    model = (
        _BaseModel
        .model_validate_json(
            f'{{"time": {value}}}'))

    assert isinstance(model.time, Time)

    assert model.time == _PYDHUM



@mark.parametrize(
    'value',
    [None,
     'not a time',
     {'time': 1},
     [1, 2],
     '+1x',
     10 ** 20])
def test_Time_pydantic_invalid(
    value: object,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    """

    with raises(ValidationError):
        _BaseModel(time=value)  # type: ignore[arg-type]



def test_Time_pydantic_schema() -> None:
    """
    Perform various tests associated with relevant routines.
    """

    schema = (
        _BaseModel
        .model_json_schema())

    time = (
        schema
        ['properties']
        ['time'])

    assert 'anyOf' in time

    types = [
        x.get('type')
        for x in
        time['anyOf']]

    assert types == [
        'string',
        'string',
        'integer',
        'number']
