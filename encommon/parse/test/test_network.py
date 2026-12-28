"""
Functions and routines associated with Enasis Network Common Library.

This file is part of Enasis Network software eco-system. Distribution
is permitted, for more information consult the project license file.
"""



from collections.abc import Callable
from typing import Any

from pytest import mark
from pytest import raises

from ..network import Network
from ..network import get_cidr_str
from ..network import get_connect_str
from ..network import get_ip_str
from ..network import get_ipv4_str
from ..network import get_ipv6_str
from ..network import get_mac_str
from ..network import get_port_int
from ..network import get_socket_str
from ..network import insubnet_ip
from ..network import isunspecified_ip
from ..network import isvalid_cidr
from ..network import isvalid_connect
from ..network import isvalid_ip
from ..network import isvalid_ipv4
from ..network import isvalid_ipv6
from ..network import isvalid_mac
from ..network import isvalid_port
from ..network import isvalid_socket
from ...types.classes import lattrs
from ...types.empty import Empty
from ...types.strings import inrepr
from ...types.strings import instr



_INVALID = [
    (get_ip_str, '456.1.2.3'),
    (get_ip_str, None),
    (get_ipv4_str, '2001:db8::'),
    (get_ipv4_str, None),
    (get_ipv6_str, '1.2.3.4'),
    (get_ipv6_str, None),
    (get_mac_str, 'azazazazazaz'),
    (get_mac_str, None),
    (get_port_int, 65536),
    (get_port_int, None),
    (get_cidr_str, '1.2.3.4/24'),
    (get_cidr_str, None),
    (get_connect_str, 'https://host:9200'),
    (get_connect_str, None),
    (get_socket_str, '/var/run/x.sock'),
    (get_socket_str, None)]



def test_Network() -> None:
    """
    Perform various tests associated with relevant routines.
    """


    naddr = Network('12.34.56.7')


    attrs = lattrs(naddr)

    assert attrs == [
        '_Network__source',
        '_Network__object']


    assert inrepr(
        "Network('12.34.",
        naddr)

    assert isinstance(
        hash(naddr), int)

    assert instr(
        '12.34.56.7/32',
        naddr)


    assert naddr == '12.34.56.7'
    assert naddr != 'invalid'


    assert naddr.source

    assert naddr.object

    assert naddr.version == 4

    assert naddr.cidr == 32

    assert naddr.address == '12.34.56.7'

    assert naddr.address_cidr == '12.34.56.7/32'

    assert naddr.address_host == '12.34.56.7/32'

    assert naddr.network == '12.34.56.7'

    assert naddr.network_cidr == '12.34.56.7/32'

    assert not naddr.broadcast

    assert naddr.netmask == '255.255.255.255'

    assert naddr.padded == '012.034.056.007'

    assert naddr.reverse == '7.56.34.12'

    assert naddr.hwaddr == '01-20-34-05-60-07'

    assert naddr.ispublic

    assert not naddr.isprivate

    assert not naddr.islinklocal

    assert not naddr.islocalhost

    assert not naddr.ismulticast

    assert not naddr.isreserved

    assert not naddr.isunspecified


    # TEST handles spaces

    assert naddr == '12.34.56.7 '

    naddr2 = Network('12.34.56.7 ')

    assert naddr == naddr2



def test_Network_ipv4() -> None:
    """
    Perform various tests associated with relevant routines.
    """


    naddr = Network('12.34.56.7/24')


    assert naddr.cidr == 24

    assert naddr.address == '12.34.56.7'

    assert naddr.address_cidr == '12.34.56.7/24'

    assert naddr.address_host == '12.34.56.7/32'

    assert naddr.network == '12.34.56.0'

    assert naddr.network_cidr == '12.34.56.0/24'

    assert naddr.broadcast == '12.34.56.255'

    assert naddr.netmask == '255.255.255.0'

    assert naddr.padded == '012.034.056.007'

    assert naddr.reverse == '7.56.34.12'

    assert naddr.hwaddr == '01-20-34-05-60-07'

    assert naddr.ispublic

    assert not naddr.isprivate

    assert not naddr.islinklocal

    assert not naddr.islocalhost

    assert not naddr.ismulticast

    assert not naddr.isreserved

    assert not naddr.isunspecified



def test_Network_ipv6() -> None:
    """
    Perform various tests associated with relevant routines.
    """


    naddr = Network('2001:db8::/64')


    assert naddr.cidr == 64

    assert naddr.address == '2001:db8::'

    assert naddr.address_cidr == '2001:db8::/64'

    assert naddr.address_host == '2001:db8::/128'

    assert naddr.network == '2001:db8::'

    assert naddr.network_cidr == '2001:db8::/64'

    assert naddr.broadcast == (
        '2001:db8::ffff:ffff:ffff:ffff')

    assert naddr.netmask == (
        'ffff:ffff:ffff:ffff::')

    with raises(ValueError):
        naddr.padded

    with raises(ValueError):
        naddr.reverse

    with raises(ValueError):
        naddr.hwaddr

    assert not naddr.ispublic

    assert naddr.isprivate

    assert not naddr.islinklocal

    assert not naddr.islocalhost

    assert not naddr.ismulticast

    assert not naddr.isreserved

    assert not naddr.isunspecified



def test_insubnet_ip() -> None:
    """
    Perform various tests associated with relevant routines.
    """

    assert insubnet_ip(
        '192.168.1.1',
        ['172.16.0.0/12',
         '192.168.0.0/16'])

    assert not insubnet_ip(
        '1.2.3.4',
        ['172.16.0.0/12',
         '192.168.0.0/16'])

    assert insubnet_ip(
        '192.168.1.1',
        ['192.168.1.1/32'])

    assert insubnet_ip(
        '192.168.1.1/32',
        '192.168.1.1/32')

    assert insubnet_ip(
        '2001:db8::',
        ['2001:db8::/128'])

    assert insubnet_ip(
        '2001:db8::',
        ['2001:db8::/32'])

    assert insubnet_ip(
        '2001:db8::/128',
        ['2001:db8::/32'])

    with raises(ValueError):

        insubnet_ip(
            'invalid',
            ['2001:db8::/32'])


    # TEST handles spaces

    assert insubnet_ip(
        '  2001:db8::/128  ',
        ['2001:db8::/32'])



@mark.parametrize(
    'expect,value',
    [(True, '1.2.3.4'),
     (True, '1.2.3.4/32'),
     (True, '1.2.3.4/24'),
     (True, '127.0.0.1'),
     (True, '172.30.200.1'),
     (True, '169.254.0.1'),
     (True, '192.88.99.1'),
     (True, 'fe80:0::/64'),
     (True, 'fe80:0::a31e'),
     (True, '2001:4860:4860::8888/128'),
     (True, '2001:4860:4860::8888'),
     # Network support
     (True, Network('2001:db8::1')),
     (True, Network('2001:db8::/64')),
     (True, Network('1.2.3.4')),
     (False, Network('::')),
     (False, Network('0.0.0.0')),  # noqa: S104
     # common slop
     (False, None),
     (False, 1),
     (False, '1'),
     (False, ''),
     # other failures
     (False, '456.1.2.3'),
     (False, 'afaf.afaf.afaf'),
     (False, 'afafafafafaf')])
def test_isvalid_ip(
    value: str | float | Network | None,
    expect: bool,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    valid = isvalid_ip(value)

    assert valid is expect



@mark.parametrize(
    'expect,value',
    [(True, '1.2.3.4'),
     (True, '1.2.3.4/32'),
     # Network support
     (True, Network('1.2.3.4')),
     (False, Network('2001:db8::1')),
     # other failures
     (False, '2001:4860:4860::8888/128'),
     (False, '2001:4860:4860::8888')])
def test_isvalid_ipv4(
    value: str | float | Network | None,
    expect: bool,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    valid = isvalid_ipv4(value)

    assert valid is expect



@mark.parametrize(
    'expect,value',
    [(True, '2001:4860:4860::8888/128'),
     (True, '2001:4860:4860::8888'),
     # Network support
     (True, Network('2001:db8::1')),
     (False, Network('1.2.3.4')),
     # other failures
     (False, '1.2.3.4'),
     (False, '1.2.3.4/32')])
def test_isvalid_ipv6(
    value: str | float | Network | None,
    expect: bool,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    valid = isvalid_ipv6(value)

    assert valid is expect



@mark.parametrize(
    'expect,value',
    [(True, '1.2.3.0/24'),
     (True, '10.0.0.0/8'),
     (True, '1.2.3.4/32'),
     (True, '2001:db8::/64'),
     (True, '2001:db8::1/128'),
     # common slop
     (False, None),
     (False, 1),
     (False, '1'),
     (False, ''),
     # other failures
     (False, '1.2.3.4'),
     (False, '1.2.3.4/24'),
     (False, '2001:db8::1/64'),
     (False, '456.1.2.3/24'),
     (False, 'hostname/24')])
def test_isvalid_cidr(
    value: str | float | None,
    expect: bool,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    valid = isvalid_cidr(value)

    assert valid is expect



@mark.parametrize(
    'expect,value',
    [(True, '0.0.0.0'),  # noqa: S104
     (True, '::'),
     (True, ' 0.0.0.0 '),
     (True, '0.0.0.0/32'),
     (True, '0.0.0.0/0'),
     (True, '::/128'),
     # Network support
     (True, Network('0.0.0.0/0')),
     # common slop
     (False, None),
     (False, 1),
     (False, '1'),
     (False, ''),
     (False, True),
     (False, False),
     # other failures
     (False, '0.0.0.1'),
     (False, '1.2.3.4'),
     (False, '10.0.0.5'),
     (False, '127.0.0.1'),
     (False, '::1'),
     (False, '2001:db8::'),
     (False, '456.1.2.3'),
     (False, 'hostname'),
     (False, 'afafafafafaf')])
def test_isunspecified_ip(
    value: str | float | Network | None,
    expect: bool,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    valid = isunspecified_ip(value)

    assert valid is expect



@mark.parametrize(
    'expect,value',
    [(True, 'afaf.afaf.afaf'),
     (True, 'afafafafafaf'),
     (True, 'af:af:af:af:af:af'),
     (True, 'af-af-af-af-af-af'),
     (True, 'af.af.af.af.af.af'),
     # common slop
     (False, None),
     (False, 1),
     (False, '1'),
     (False, ''),
     # other failures
     (False, '1.2.3.4'),
     (False, 'azaz.azaz.azaz'),
     (False, 'azazazazazaz'),
     (False, 'az.az.az.az.az.az'),
     (False, 'az-az-az-az-az-az'),
     (False, 'az:az:az:az:az:az')])
def test_isvalid_mac(
    value: str | float | None,
    expect: bool,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    valid = isvalid_mac(value)

    assert valid is expect



@mark.parametrize(
    'expect,value',
    [(True, 65535),
     (True, 100),
     (True, 0),
     # common slop
     (False, None),
     (True, 1),
     (True, '1'),
     (False, ''),
     # other failures
     (False, 65537),
     (False, -1)])
def test_isvalid_port(
    value: str | float | None,
    expect: bool,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    valid = isvalid_port(value)

    assert valid is expect



@mark.parametrize(
    'expect,value',
    [(True, 'localhost'),
     (True, 'localhost:9200'),
     (True, 'host.domain.tld:443'),
     (True, '1.2.3.4'),
     (True, '1.2.3.4:9200'),
     # common slop
     (False, None),
     (False, 1),
     (True, '1'),
     (False, ''),
     # other failures
     (False, 'host:'),
     (False, ':9200'),
     (False, 'host name'),
     (False, '1.2.3.4:99999'),
     (False, '1.2.3.4/24'),
     (False, '2001:db8::1'),
     (False, 'https://host:9200'),
     (False, 'host:9200/path')])
def test_isvalid_connect(
    value: str | float | None,
    expect: bool,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    valid = isvalid_connect(value)

    assert valid is expect



@mark.parametrize(
    'expect,value',
    [(True, 'unix:///var/run/mysqld/mysqld.sock'),
     (True, 'unix://relative.sock'),
     # common slop
     (False, None),
     (False, 1),
     (False, '1'),
     (False, ''),
     # other failures
     (False, '/var/run/mysqld/mysqld.sock'),
     (False, 'unix:///bad space.sock'),
     (False, 'unix://'),
     (False, 'tcp://localhost:3306')])
def test_isvalid_socket(
    value: str | float | None,
    expect: bool,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    valid = isvalid_socket(value)

    assert valid is expect



@mark.parametrize(
    'expect,value',
    [('1.2.3.4', '1.2.3.4'),
     ('1.2.3.4', ' 1.2.3.4 '),
     ('1.2.3.4/24', '1.2.3.4/24'),
     ('2001:db8::', '2001:DB8::'),
     ('fe80:0::a31e', 'fe80:0::a31e'),
     # Network support
     ('2001:db8::1/128', Network('2001:DB8::1')),
     ('2001:db8::/64', Network('2001:db8::/64')),
     ('1.2.3.4/32', Network('1.2.3.4'))])
def test_get_ip_str(
    value: str | float | Network | None,
    expect: str,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    returned = get_ip_str(value)

    assert returned == expect



@mark.parametrize(
    'expect,value',
    [('1.2.3.4', '1.2.3.4'),
     ('1.2.3.4', ':ffff:1.2.3.4'),
     ('1.2.3.4/32', '1.2.3.4/32'),
     # Network support
     ('1.2.3.4/32', Network('1.2.3.4'))])
def test_get_ipv4_str(
    value: str | float | Network | None,
    expect: str,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    returned = get_ipv4_str(value)

    assert returned == expect



@mark.parametrize(
    'expect,value',
    [('2001:db8::', '2001:DB8::'),
     ('2001:db8::/64', '2001:db8::/64'),
     # Network support
     ('2001:db8::1/128', Network('2001:DB8::1')),
     ('2001:db8::/64', Network('2001:db8::/64'))])
def test_get_ipv6_str(
    value: str | float | Network | None,
    expect: str,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    returned = get_ipv6_str(value)

    assert returned == expect



@mark.parametrize(
    'expect,value',
    [('1.2.3.0/24', '1.2.3.0/24'),
     ('1.2.3.0/24', ' 1.2.3.0/24 '),
     ('1.2.3.4/32', '1.2.3.4/32'),
     ('2001:db8::/64', '2001:DB8::/64')])
def test_get_cidr_str(
    value: str | float | None,
    expect: str,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    returned = get_cidr_str(value)

    assert returned == expect



@mark.parametrize(
    'expect,value',
    [('af-af-af-af-af-af', 'afafafafafaf'),
     ('af-af-af-af-af-af', 'af:af:af:af:af:af'),
     ('af-af-af-af-af-af', 'af-af-af-af-af-af'),
     ('af-af-af-af-af-af', ' AF.AF.AF.AF.AF.AF ')])
def test_get_mac_str(
    value: str | float | None,
    expect: str,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    returned = get_mac_str(value)

    assert returned == expect



@mark.parametrize(
    'expect,value',
    [(65535, 65535),
     (443, '443'),
     (0, 0)])
def test_get_port_int(
    value: str | float | None,
    expect: int,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    returned = get_port_int(value)

    assert returned == expect



@mark.parametrize(
    'expect,value',
    [('localhost', ' localhost '),
     ('localhost:9200', 'localhost:9200'),
     ('host.domain.tld:443', ' Host.Domain.TLD:443 '),
     ('1.2.3.4:9200', '1.2.3.4:9200')])
def test_get_connect_str(
    value: str | float | None,
    expect: str,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    returned = get_connect_str(value)

    assert returned == expect



@mark.parametrize(
    'expect,value',
    [('unix:///var/run/mysqld/mysqld.sock',
      'unix:///var/run/mysqld/mysqld.sock'),
     ('unix:///Tmp/Redis.sock',
      ' unix:///Tmp/Redis.sock ')])
def test_get_socket_str(
    value: str | float | None,
    expect: str,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    returned = get_socket_str(value)

    assert returned == expect



@mark.parametrize(
    'callback,value',
    _INVALID)
def test_get_invalid(
    callback: Callable[..., Any],
    value: str | float | None,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param callback: Function that will be called with item.
    :param value: Input that will be processed and returned.
    """

    returned = callback(value, False)

    assert returned is Empty



@mark.parametrize(
    'callback,value',
    _INVALID)
def test_get_raises(
    callback: Callable[..., Any],
    value: str | float | None,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param callback: Function that will be called with item.
    :param value: Input that will be processed and returned.
    """

    with raises(ValueError):
        callback(value)
