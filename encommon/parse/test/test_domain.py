"""
Functions and routines associated with Enasis Network Common Library.

This file is part of Enasis Network software eco-system. Distribution
is permitted, for more information consult the project license file.
"""



from collections.abc import Callable
from typing import Any

from pytest import mark
from pytest import raises

from ..domain import get_addn_str
from ..domain import get_addom_str
from ..domain import get_adgroup_str
from ..domain import get_adhost_str
from ..domain import get_aduser_str
from ..domain import get_agent_str
from ..domain import get_dns_str
from ..domain import get_email_str
from ..domain import get_fqdn_str
from ..domain import get_group_str
from ..domain import get_host_str
from ..domain import get_user_str
from ..domain import isvalid_addn
from ..domain import isvalid_addom
from ..domain import isvalid_adgroup
from ..domain import isvalid_adhost
from ..domain import isvalid_aduser
from ..domain import isvalid_agent
from ..domain import isvalid_dns
from ..domain import isvalid_email
from ..domain import isvalid_fqdn
from ..domain import isvalid_group
from ..domain import isvalid_host
from ..domain import isvalid_user
from ...types.empty import Empty



_LONG = 'x' * 65

_INVALID = [
    (get_dns_str, 'hostname$'),
    (get_dns_str, None),
    (get_fqdn_str, 'hostname'),
    (get_fqdn_str, 'host..tld'),
    (get_fqdn_str, None),
    (get_host_str, 'user@domain.tld'),
    (get_host_str, '.hostname'),
    (get_host_str, r'domain\\ $'),
    (get_host_str, None),
    (get_user_str, 'username$'),
    (get_user_str, None),
    (get_user_str, ''),
    (get_email_str, None),
    (get_email_str, 'user@'),
    (get_agent_str, 'agent$'),
    (get_agent_str, 'x" or "*'),
    (get_agent_str, None),
    (get_group_str, 'grpname$'),
    (get_group_str, '.grpname'),
    (get_group_str, None),
    (get_addn_str, 'cn=bob'),
    (get_addn_str, None),
    (get_addom_str, 'user@domain.tld'),
    (get_addom_str, None),
    (get_adhost_str, 'hostname'),
    (get_adhost_str, rf'domain\\{_LONG}'),
    (get_adhost_str, None),
    (get_aduser_str, 'username'),
    (get_aduser_str, r'domain\\username$'),
    (get_aduser_str, rf'domain\\{_LONG}'),
    (get_aduser_str, None),
    (get_adgroup_str, 'grpname'),
    (get_adgroup_str, r'domain\\grpname$'),
    (get_adgroup_str, rf'domain\\{_LONG}'),
    (get_adgroup_str, None)]



@mark.parametrize(
    'expect,value',
    [(True, 'hostname'),
     (True, 'domain.tld'),
     (True, 'host.domain.tld'),
     # common slop
     (False, None),
     (True, 1),
     (True, '1'),
     (False, ''),
     # other failures
     (False, 'hostname$'),
     (False, 'host name'),
     (False, r'domain\\hostname'),
     (False, 'user@domain.tld')])
def test_isvalid_dns(
    value: str | float | None,
    expect: bool,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    valid = isvalid_dns(value)

    assert valid is expect



@mark.parametrize(
    'expect,value',
    [(True, 'host.domain.tld'),
     (True, 'host.domain.tld.'),
     (True, 'host.domain.tld$'),
     (True, r'DOMAIN\\host.domain.tld'),
     (True, '1.2.3.4'),
     # common slop
     (False, None),
     (False, 1),
     (False, '1'),
     (False, ''),
     # other failures
     (False, 'hostname'),
     (False, 'hostname.'),
     (False, 'host..tld'),
     (False, 'host name.tld'),
     (False, 'user@domain.tld')])
def test_isvalid_fqdn(
    value: str | float | None,
    expect: bool,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    valid = isvalid_fqdn(value)

    assert valid is expect



@mark.parametrize(
    'expect,value',
    [(True, 'hostname'),
     (True, 'hostname$'),
     (True, 'host name'),
     (True, 'host.domain.tld'),
     (True, 'afafafafafaf'),
     (True, 'abc-def-012-345'),
     # common slop
     (False, None),
     (True, 1),
     (True, '1'),
     (False, ''),
     # other failures
     (True, r'domain\\hostname'),
     (False, 'user@domain.tld'),
     (False, '192.168.143.2'),
     (False, 'afaf.afaf.afaf'),
     (False, 'af-af-af-af-af-af')])
def test_isvalid_host(
    value: str | float | None,
    expect: bool,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    valid = isvalid_host(value)

    assert valid is expect



@mark.parametrize(
    'expect,value',
    [(True, 'username'),
     (True, 'user name'),
     (True, 'user@domain.tld'),
     (True, 'host.domain.tld'),
     (True, 'agent_name@system.fqdn.whatever'),
     (True, 'afafafafafaf'),
     (True, 'abc-def-012-345'),
     # common slop
     (False, None),
     (True, 1),
     (True, '1'),
     (False, ''),
     # other failures
     (False, 'username$'),
     (True, r'domain\\username'),
     (False, 'user tee<h>ee'),
     (False, '192.168.143.2'),
     (False, 'af:af:af:af:af:af')])
def test_isvalid_user(
    value: str | float | None,
    expect: bool,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    valid = isvalid_user(value)

    assert valid is expect



@mark.parametrize(
    'expect,value',
    [(True, 'user@domain.tld'),
     (True, 'mailto:user@domain.tld'),
     (True, 'first last@domain.tld'),
     (True, 'smtp:user@domain.tld'),
     (True, 'agent_name@system.fqdn.whatever'),
     # common slop
     (False, None),
     (False, 1),
     (False, '1'),
     (False, ''),
     # other failures
     (False, 'user'),
     (False, 'user@'),
     (False, 'host.domain.tld'),
     (False, r'domain\\username'),
     (False, 'x" or "*@domain.tld'),
     (False, '<b>@domain.tld'),
     (False, r'bob\@domain.tld'),
     (False, 'bob\n@domain.tld')])
def test_isvalid_email(
    value: str | float | None,
    expect: bool,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    valid = isvalid_email(value)

    assert valid is expect



@mark.parametrize(
    'expect,value',
    [(True, '0oa1abcdef'),
     (True, 'user@agentid'),
     (True, 'user@domain.tld'),
     (True, r'domain\\agent'),
     (True, 'arn:aws:iam::123:role/agent'),
     (True, 'spiffe://domain.tld/ns/agent'),
     (True, 'client_id:abc|def=ghi'),
     (True, 'agent name'),
     (True, 'a' * 256),
     (True, 'afafafafafaf'),
     (True, 'abc-def-012-345'),
     (True, '-abcdef012345'),
     # common slop
     (False, None),
     (False, True),
     (True, 1),
     (True, '1'),
     (False, ''),
     # other failures
     (False, 'a' * 257),
     (False, 'agent$'),
     (False, '192.168.143.2'),
     (False, 'af:af:af:af:af:af'),
     (False, 'afaf.afaf.afaf'),
     (False, '0.0.0.0'),  # noqa: S104
     (False, '::'),
     (False, 'agent\nid'),
     (False, 'x" or "*'),
     (False, 'agent\\'),
     (False, '<script>agent</script>'),
     (False, 'x"<b>@domain.tld'),
     (False, r'a@b\c.tld')])
def test_isvalid_agent(
    value: str | float | None,
    expect: bool,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    valid = isvalid_agent(value)

    assert valid is expect



@mark.parametrize(
    'expect,value',
    [(True, 'domain users'),
     (True, r'domain\\grpname'),
     (True, 'grp-name'),
     # common slop
     (False, None),
     (True, 1),
     (True, '1'),
     (False, ''),
     # other failures
     (False, 'grpname$'),
     (False, '.grpname'),
     (False, r' \\grpname')])
def test_isvalid_group(
    value: str | float | None,
    expect: bool,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    valid = isvalid_group(value)

    assert valid is expect



@mark.parametrize(
    'expect,value',
    [(True, 'cn=bob,dc=acme,dc=com'),
     (True, 'CN=Bob Smith,DC=acme,DC=com'),
     # common slop
     (False, None),
     (False, 1),
     (False, ''),
     # other failures
     (False, 'dc=acme,dc=com'),
     (False, 'cn=bob'),
     (False, 'acme.com')])
def test_isvalid_addn(
    value: str | float | None,
    expect: bool,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    valid = isvalid_addn(value)

    assert valid is expect



@mark.parametrize(
    'expect,value',
    [(True, 'acme.com'),
     (True, r'ACME\\Bob'),
     (True, 'CN=Bob,DC=acme,DC=com'),
     # common slop
     (False, None),
     (True, 1),
     (False, ''),
     # other failures
     (False, 'acme.com!'),
     (False, 'user@domain.tld')])
def test_isvalid_addom(
    value: str | float | None,
    expect: bool,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    valid = isvalid_addom(value)

    assert valid is expect



@mark.parametrize(
    'expect,value',
    [(True, r'DOMAIN\\hostname'),
     (True, r'domain\\hostname$'),
     # common slop
     (False, None),
     (False, 1),
     (False, ''),
     # other failures
     (False, 'hostname'),
     (False, r'domain\\user@domain.tld')])
def test_isvalid_adhost(
    value: str | float | None,
    expect: bool,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    valid = isvalid_adhost(value)

    assert valid is expect



@mark.parametrize(
    'expect,value',
    [(True, r'DOMAIN\\UserName'),
     (True, r'domain\\user name'),
     # common slop
     (False, None),
     (False, 1),
     (False, ''),
     # other failures
     (False, 'username'),
     (False, r'domain\\username$')])
def test_isvalid_aduser(
    value: str | float | None,
    expect: bool,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    valid = isvalid_aduser(value)

    assert valid is expect



@mark.parametrize(
    'expect,value',
    [(True, r'DOMAIN\\GrpName'),
     (True, r'domain\\grp name'),
     # common slop
     (False, None),
     (False, 1),
     (False, ''),
     # other failures
     (False, 'grpname'),
     (False, r'domain\\grpname$')])
def test_isvalid_adgroup(
    value: str | float | None,
    expect: bool,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    valid = isvalid_adgroup(value)

    assert valid is expect



@mark.parametrize(
    'expect,value',
    [('domain.tld', 'domain.tld'),
     ('domain.tld', ' Domain.TLD '),
     ('1', 1)])
def test_get_dns_str(
    value: str | float | None,
    expect: str,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    returned = get_dns_str(value)

    assert returned == expect



@mark.parametrize(
    'expect,value',
    [('host.domain.tld', 'host.domain.tld'),
     ('host.domain.tld', ' Host.Domain.TLD '),
     ('host.domain.tld', 'host.domain.tld.'),
     ('host.domain.tld', 'host.domain.tld$'),
     ('host.domain.tld', r'DOMAIN\\host.domain.tld$'),
     ('1.2.3.4', '1.2.3.4')])
def test_get_fqdn_str(
    value: str | float | None,
    expect: str,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    returned = get_fqdn_str(value)

    assert returned == expect



@mark.parametrize(
    'expect,value',
    [('hostname', 'hostname'),
     ('hostname', ' HOSTNAME '),
     ('hostname', 'hostname$'),
     ('host', 'host.domain.tld'),
     ('host name', 'host name'),
     ('hostname', r'DOMAIN\\hostname'),
     ('afafafafafaf', 'afafafafafaf'),
     ('1', 1)])
def test_get_host_str(
    value: str | float | None,
    expect: str,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    returned = get_host_str(value)

    assert returned == expect



@mark.parametrize(
    'expect,value',
    [('username', 'username'),
     ('user name', ' USER NAME '),
     ('user', 'user@domain.tld'),
     ('agent_name', 'agent_name@system.fqdn.whatever'),
     ('host.domain.tld', 'host.domain.tld'),
     ('username', r'DOMAIN\\UserName'),
     ('bob', r'Acme (Azure)\\Bob'),
     ('1', 1)])
def test_get_user_str(
    value: str | float | None,
    expect: str,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    returned = get_user_str(value)

    assert returned == expect



@mark.parametrize(
    'parse',
    [get_user_str,
     get_agent_str])
def test_get_user_str_long(
    parse: Callable[..., Any],
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param parse: Function which will parse the long value.
    """

    value = (
        ('a' * 1100)
        + r'(b)\\user')

    assert parse(value, False) is Empty

    with raises(ValueError):
        parse(value)



@mark.parametrize(
    'expect,value',
    [('user@domain.tld', ' USER@Domain.TLD '),
     ('user@domain.tld', 'mailto:user@domain.tld'),
     ('user@domain.tld', 'smtp:user@domain.tld')])
def test_get_email_str(
    value: str | float | None,
    expect: str,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    returned = get_email_str(value)

    assert returned == expect



@mark.parametrize(
    'expect,value',
    [('agent name', ' AGENT Name '),
     ('user@agentid', 'User@AgentID'),
     ('arn:aws:iam::123:role/agent',
      'arn:aws:iam::123:role/Agent'),
     ('agent', r'DOMAIN\\Agent'),
     ('agent', r'Acme (Azure)\\Agent'),
     ('agent@okta.com', 'mailto:Agent@Okta.com'),
     ('b@domain.tld', r'a\b@domain.tld'),
     ('1', 1)])
def test_get_agent_str(
    value: str | float | None,
    expect: str,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    returned = get_agent_str(value)

    assert returned == expect



@mark.parametrize(
    'expect,value',
    [('domain users', ' Domain Users '),
     ('grpname', r'DOMAIN\\GrpName'),
     ('1', 1)])
def test_get_group_str(
    value: str | float | None,
    expect: str,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    returned = get_group_str(value)

    assert returned == expect



@mark.parametrize(
    'expect,value',
    [('cn=bob,dc=acme,dc=com',
      ' CN=Bob,DC=acme,DC=com ')])
def test_get_addn_str(
    value: str | float | None,
    expect: str,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    returned = get_addn_str(value)

    assert returned == expect



@mark.parametrize(
    'expect,value',
    [('acme.com', ' ACME.com '),
     ('acme', r'ACME\\Bob'),
     ('acme', r'ACME\\hostname$'),
     ('acme.com', 'CN=Bob,DC=acme,DC=com'),
     ('domain', r'domain\\user@domain.tld')])
def test_get_addom_str(
    value: str | float | None,
    expect: str,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    returned = get_addom_str(value)

    assert returned == expect



@mark.parametrize(
    'expect,value',
    [(r'domain\\grpname', r' DOMAIN\\GrpName ')])
def test_get_adgroup_str(
    value: str | float | None,
    expect: str,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    returned = get_adgroup_str(value)

    assert returned == expect



@mark.parametrize(
    'expect,value',
    [(r'domain\\hostname', r' DOMAIN\\hostname ')])
def test_get_adhost_str(
    value: str | float | None,
    expect: str,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    returned = get_adhost_str(value)

    assert returned == expect



@mark.parametrize(
    'expect,value',
    [(r'domain\\username', r' DOMAIN\\UserName ')])
def test_get_aduser_str(
    value: str | float | None,
    expect: str,
) -> None:
    """
    Perform various tests associated with relevant routines.

    :param value: Input that will be processed and returned.
    :param expect: Expected output from the testing routine.
    """

    returned = get_aduser_str(value)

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
