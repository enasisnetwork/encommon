"""
Functions and routines associated with Enasis Network Common Library.

This file is part of Enasis Network software eco-system. Distribution
is permitted, for more information consult the project license file.
"""



from re import compile
from re import match as re_match
from re import sub as re_sub

from .network import VALID_MAC
from .network import isunspecified_ip
from .network import isvalid_ip
from .pattern import isvalid_hex
from ..types.empty import Empty
from ..types.empty import EmptyType
from ..types.strings import strplwr



VALID_ADDN = compile(
    r'^cn\=.+?\,(?=dc)((dc=[^\,]+\,?){1,})$')

VALID_ADDOMAIN = compile(
    r'^[a-zA-Z\d\-_\.\s]+$')

VALID_DNS = compile(
    r'^(([a-zA-Z\d_]|[a-zA-Z\d_][a-zA-Z\d\-_]'
    r'*[a-zA-Z\d_])\.)*([A-Za-z\d_]'
    r'|[A-Za-z\d_][A-Za-z\d\-_]*[A-Za-z\d])$')

VALID_EMAIL = compile(
    r'^((mailto|smtp):)?[^\@\x00-\x1f\x7f\"<>\\]+\@'
    f'({VALID_DNS.pattern[1:-1]})$')

VALID_GROUP = compile(
    r'^[^\.\s\\]([^\\\n]+)?$')

VALID_HOST = compile(
    r'^[a-zA-Z\d\-_\.\s]+\$?$')

VALID_USER = compile(
    r'^[^\"\[\]:;|=*?<>\/\\,]*'
    r'[^\"\[\]:;|=*?<>\/\\,.]$')

VALENCE_ADUSER = compile(
    r'^[\s\S]+\([^\)]+\)[\\]+')

VALID_AGENT = compile(
    r'^[^\x00-\x1f\x7f\"<>\\]+$')

VALID_ADGROUP = compile(
    rf'^({VALID_ADDOMAIN.pattern[1:-1]})[\\]+'
    f'({VALID_USER.pattern[1:-1]})$')

VALID_ADHOST = compile(
    rf'^({VALID_ADDOMAIN.pattern[1:-1]})[\\]+'
    f'({VALID_HOST.pattern[1:-1]})$')

VALID_ADUSER = compile(
    rf'^({VALID_ADDOMAIN.pattern[1:-1]})[\\]+'
    f'({VALID_USER.pattern[1:-1]})$')



def isvalid_dns(
    value: str | float | None,
) -> bool:
    """
    Return the boolean indicating whether the value is valid.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types,
       performed in the helper function that this one calls.
       It indicates when the related get function will work.

    :param value: Value that will be validated by function.
    :returns: Boolean indicating whether the value is valid.
    """

    returned = get_dns_str(
        value, False)

    return returned is not Empty



def isvalid_fqdn(
    value: str | float | None,
) -> bool:
    """
    Return the boolean indicating whether the value is valid.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types,
       performed in the helper function that this one calls.
       It indicates when the related get function will work.

    :param value: Value that will be validated by function.
    :returns: Boolean indicating whether the value is valid.
    """

    returned = get_fqdn_str(
        value, False)

    return returned is not Empty



def isvalid_host(
    value: str | float | None,
) -> bool:
    """
    Return the boolean indicating whether the value is valid.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types,
       performed in the helper function that this one calls.
       It indicates when the related get function will work.

    :param value: Value that will be validated by function.
    :returns: Boolean indicating whether the value is valid.
    """

    returned = get_host_str(
        value, False)

    return returned is not Empty



def isvalid_user(
    value: str | float | None,
) -> bool:
    """
    Return the boolean indicating whether the value is valid.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types,
       performed in the helper function that this one calls.
       It indicates when the related get function will work.

    :param value: Value that will be validated by function.
    :returns: Boolean indicating whether the value is valid.
    """

    returned = get_user_str(
        value, False)

    return returned is not Empty



def isvalid_email(
    value: str | float | None,
) -> bool:
    """
    Return the boolean indicating whether the value is valid.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types,
       performed in the helper function that this one calls.
       It indicates when the related get function will work.

    :param value: Value that will be validated by function.
    :returns: Boolean indicating whether the value is valid.
    """

    returned = get_email_str(
        value, False)

    return returned is not Empty



def isvalid_agent(
    value: str | float | None,
) -> bool:
    """
    Return the boolean indicating whether the value is valid.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types,
       performed in the helper function that this one calls.
       It indicates when the related get function will work.

    :param value: Value that will be validated by function.
    :returns: Boolean indicating whether the value is valid.
    """

    returned = get_agent_str(
        value, False)

    return returned is not Empty



def isvalid_group(
    value: str | float | None,
) -> bool:
    """
    Return the boolean indicating whether the value is valid.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types,
       performed in the helper function that this one calls.
       It indicates when the related get function will work.

    :param value: Value that will be validated by function.
    :returns: Boolean indicating whether the value is valid.
    """

    returned = get_group_str(
        value, False)

    return returned is not Empty



def isvalid_addn(
    value: str | float | None,
) -> bool:
    """
    Return the boolean indicating whether the value is valid.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types,
       performed in the helper function that this one calls.
       It indicates when the related get function will work.

    :param value: Value that will be validated by function.
    :returns: Boolean indicating whether the value is valid.
    """

    returned = get_addn_str(
        value, False)

    return returned is not Empty



def isvalid_addom(
    value: str | float | None,
) -> bool:
    """
    Return the boolean indicating whether the value is valid.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types,
       performed in the helper function that this one calls.
       It indicates when the related get function will work.

    :param value: Value that will be validated by function.
    :returns: Boolean indicating whether the value is valid.
    """

    returned = get_addom_str(
        value, False)

    return returned is not Empty



def isvalid_adhost(
    value: str | float | None,
) -> bool:
    """
    Return the boolean indicating whether the value is valid.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types,
       performed in the helper function that this one calls.
       It indicates when the related get function will work.

    :param value: Value that will be validated by function.
    :returns: Boolean indicating whether the value is valid.
    """

    returned = get_adhost_str(
        value, False)

    return returned is not Empty



def isvalid_aduser(
    value: str | float | None,
) -> bool:
    """
    Return the boolean indicating whether the value is valid.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types,
       performed in the helper function that this one calls.
       It indicates when the related get function will work.

    :param value: Value that will be validated by function.
    :returns: Boolean indicating whether the value is valid.
    """

    returned = get_aduser_str(
        value, False)

    return returned is not Empty



def isvalid_adgroup(
    value: str | float | None,
) -> bool:
    """
    Return the boolean indicating whether the value is valid.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types,
       performed in the helper function that this one calls.
       It indicates when the related get function will work.

    :param value: Value that will be validated by function.
    :returns: Boolean indicating whether the value is valid.
    """

    returned = get_adgroup_str(
        value, False)

    return returned is not Empty



def get_dns_str(
    value: str | float | None,
    raises: bool = True,
) -> str | EmptyType:
    """
    Return the processed normalized value from the provided.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types.
       Returns empty when invalid and not raising exception.

    :param value: Value that will be processed by function.
    :param raises: Raise exception when value is not valid.
    :returns: Processed normalized value from the provided.
    """

    assert isinstance(raises, bool)

    if (isinstance(value, int | float)
            and not isinstance(value, bool)):
        value = str(value)

    if not isinstance(value, str):

        if raises is True:
            raise ValueError('value')

        return Empty


    value = strplwr(value)

    match = (
        re_match(VALID_DNS, value)
        if len(value) <= 253
        else None)

    if match is None:

        if raises is True:
            raise ValueError('value')

        return Empty

    return value



def get_fqdn_str(
    value: str | float | None,
    raises: bool = True,
) -> str | EmptyType:
    """
    Return the processed normalized value from the provided.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types.
       Returns empty when invalid and not raising exception.

    .. note::
       Unlike the host function, this retains the full name,
       only removing the domain prefix, machine suffix, and
       trailing dot, then requiring more than one DNS label.

    :param value: Value that will be processed by function.
    :param raises: Raise exception when value is not valid.
    :returns: Processed normalized value from the provided.
    """

    assert isinstance(raises, bool)

    if (isinstance(value, int | float)
            and not isinstance(value, bool)):
        value = str(value)

    if not isinstance(value, str):

        if raises is True:
            raise ValueError('value')

        return Empty


    value = strplwr(value)

    adhost = get_adhost_str(
        value, False)

    if adhost is not Empty:

        value = re_sub(
            VALID_ADHOST,
            r'\2', value)

    value = value.removesuffix('$')

    value = value.removesuffix('.')

    returned = (
        get_dns_str(value, False)
        if '.' in value else Empty)

    if returned is Empty:

        if raises is True:
            raise ValueError('value')

        return Empty

    return returned



def get_host_str(  # noqa: CFQ004
    value: str | float | None,
    raises: bool = True,
) -> str | EmptyType:
    """
    Return the processed normalized value from the provided.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types.
       Returns empty when invalid and not raising exception.

    :param value: Value that will be processed by function.
    :param raises: Raise exception when value is not valid.
    :returns: Processed normalized value from the provided.
    """

    assert isinstance(raises, bool)

    if (isinstance(value, int | float)
            and not isinstance(value, bool)):
        value = str(value)

    if not isinstance(value, str):

        if raises is True:
            raise ValueError('value')

        return Empty


    value = strplwr(value)

    adhost = get_adhost_str(
        value, False)

    if adhost is not Empty:

        value = re_sub(
            VALID_ADHOST,
            r'\2', value)

    invalid = (
        not 0 < len(value) <= 64
        or (re_match(VALID_MAC, value)
            and not isvalid_hex(value))
        or isvalid_ip(value)
        or isunspecified_ip(value)
        or not re_match(VALID_HOST, value))

    if invalid is True:

        if raises is True:
            raise ValueError('value')

        return Empty

    value = (
        value
        .split('.', 1)
        [0])

    value = value.removesuffix('$')

    value = value.strip()

    if not value:

        if raises is True:
            raise ValueError('value')

        return Empty

    return value



def get_user_str(
    value: str | float | None,
    raises: bool = True,
) -> str | EmptyType:
    """
    Return the processed normalized value from the provided.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types.
       Returns empty when invalid and not raising exception.

    :param value: Value that will be processed by function.
    :param raises: Raise exception when value is not valid.
    :returns: Processed normalized value from the provided.
    """

    assert isinstance(raises, bool)

    if (isinstance(value, int | float)
            and not isinstance(value, bool)):
        value = str(value)

    if (not isinstance(value, str)
            or len(value) > 1024):

        if raises is True:
            raise ValueError('value')

        return Empty


    value = strplwr(value)

    value = re_sub(
        VALENCE_ADUSER,
        '', value)


    aduser = get_aduser_str(
        value, False)

    if aduser is not Empty:

        value = re_sub(
            VALID_ADUSER,
            r'\2', value)

    else:

        email = get_email_str(
            value, False)

        if email is not Empty:
            value = (
                str(email)
                .split('@', 1)
                [0])

    invalid = (
        not 0 < len(value) <= 80
        or (re_match(VALID_MAC, value)
            and not isvalid_hex(value))
        or value.endswith('$')
        or isvalid_ip(value)
        or isunspecified_ip(value)
        or not re_match(VALID_USER, value))

    if invalid is True:

        if raises is True:
            raise ValueError('value')

        return Empty

    return value.strip()



def get_email_str(
    value: str | float | None,
    raises: bool = True,
) -> str | EmptyType:
    """
    Return the processed normalized value from the provided.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types.
       Returns empty when invalid and not raising exception.

    :param value: Value that will be processed by function.
    :param raises: Raise exception when value is not valid.
    :returns: Processed normalized value from the provided.
    """

    assert isinstance(raises, bool)

    if (isinstance(value, int | float)
            and not isinstance(value, bool)):
        value = str(value)

    if not isinstance(value, str):

        if raises is True:
            raise ValueError('value')

        return Empty


    value = strplwr(value)

    match = (
        re_match(VALID_EMAIL, value)
        if 0 < len(value) <= 113
        else None)

    if match is None:

        if raises is True:
            raise ValueError('value')

        return Empty

    if value.startswith('mailto:'):
        value = value[7:]

    elif value.startswith('smtp:'):
        value = value[5:]

    return value



def get_agent_str(
    value: str | float | None,
    raises: bool = True,
) -> str | EmptyType:
    """
    Return the processed normalized value from the provided.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types.
       Returns empty when invalid and not raising exception.

    .. note::
       Deliberately more lax than :func:`get_user_str` as the
       providers emit opaque ids, client ids, ARNs, and owner
       scoped names like 'user@agentid'. Email is not reduced
       to the local part, but the AD domain and email scheme
       are removed same as for usernames. Control characters
       and those unsafe for search and rendering are rejected.

    :param value: Value that will be processed by function.
    :param raises: Raise exception when value is not valid.
    :returns: Processed normalized value from the provided.
    """

    assert isinstance(raises, bool)

    if (isinstance(value, int | float)
            and not isinstance(value, bool)):
        value = str(value)

    if (not isinstance(value, str)
            or len(value) > 1024):

        if raises is True:
            raise ValueError('value')

        return Empty


    value = strplwr(value)

    value = re_sub(
        VALENCE_ADUSER,
        '', value)

    value = re_sub(
        rf'^({VALID_ADDOMAIN.pattern[1:-1]})[\\]+',
        '', value)

    email = get_email_str(
        value, False)

    if email is not Empty:
        value = str(email)

    value = value.strip()

    invalid = (
        not 0 < len(value) <= 256
        or (re_match(VALID_MAC, value)
            and not isvalid_hex(value))
        or value.endswith('$')
        or isvalid_ip(value)
        or isunspecified_ip(value)
        or not re_match(VALID_AGENT, value))

    if invalid is True:

        if raises is True:
            raise ValueError('value')

        return Empty

    return value



def get_group_str(  # noqa: CFQ004
    value: str | float | None,
    raises: bool = True,
) -> str | EmptyType:
    """
    Return the processed normalized value from the provided.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types.
       Returns empty when invalid and not raising exception.

    :param value: Value that will be processed by function.
    :param raises: Raise exception when value is not valid.
    :returns: Processed normalized value from the provided.
    """

    assert isinstance(raises, bool)

    if (isinstance(value, int | float)
            and not isinstance(value, bool)):
        value = str(value)

    if not isinstance(value, str):

        if raises is True:
            raise ValueError('value')

        return Empty


    value = strplwr(value)

    if (not 0 < len(value) <= 263
            or value.endswith('$')):

        if raises is True:
            raise ValueError('value')

        return Empty

    adgroup = get_adgroup_str(
        value, False)

    if adgroup is not Empty:

        return re_sub(
            VALID_ADGROUP,
            r'\2', value)

    if not re_match(VALID_GROUP, value):

        if raises is True:
            raise ValueError('value')

        return Empty

    return value



def get_addn_str(
    value: str | float | None,
    raises: bool = True,
) -> str | EmptyType:
    """
    Return the processed normalized value from the provided.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types.
       Returns empty when invalid and not raising exception.

    :param value: Value that will be processed by function.
    :param raises: Raise exception when value is not valid.
    :returns: Processed normalized value from the provided.
    """

    assert isinstance(raises, bool)

    if (isinstance(value, int | float)
            and not isinstance(value, bool)):
        value = str(value)

    if not isinstance(value, str):

        if raises is True:
            raise ValueError('value')

        return Empty


    value = strplwr(value)

    if (not 0 < len(value) <= 2048
            or not re_match(VALID_ADDN, value)):

        if raises is True:
            raise ValueError('value')

        return Empty

    return value



def get_addom_str(  # noqa: CFQ004
    value: str | float | None,
    raises: bool = True,
) -> str | EmptyType:
    """
    Return the processed normalized value from the provided.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types.
       Returns empty when invalid and not raising exception.

    :param value: Value that will be processed by function.
    :param raises: Raise exception when value is not valid.
    :returns: Processed normalized value from the provided.
    """

    assert isinstance(raises, bool)

    if (isinstance(value, int | float)
            and not isinstance(value, bool)):
        value = str(value)

    if not isinstance(value, str):

        if raises is True:
            raise ValueError('value')

        return Empty


    value = strplwr(value)


    _adhost = get_adhost_str(
        value, False)

    if _adhost is not Empty:
        return re_sub(
            VALID_ADHOST,
            r'\1', value)

    _aduser = get_aduser_str(
        value, False)

    if _aduser is not Empty:
        return re_sub(
            VALID_ADUSER,
            r'\1', value)

    _addn = get_addn_str(
        value, False)


    if _addn is not Empty:

        match = re_match(
            VALID_ADDN, value)

        assert match is not None

        return '.'.join([
            x[3:] for x in
            (match.group(1)
             .split(','))
            if x])

    if (0 < len(value) <= 64
            and re_match(VALID_ADDOMAIN, value)):
        return value

    if raises is True:
        raise ValueError('value')

    return Empty



def get_adgroup_str(  # noqa: CFQ004
    value: str | float | None,
    raises: bool = True,
) -> str | EmptyType:
    """
    Return the processed normalized value from the provided.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types.
       Returns empty when invalid and not raising exception.

    :param value: Value that will be processed by function.
    :param raises: Raise exception when value is not valid.
    :returns: Processed normalized value from the provided.
    """

    assert isinstance(raises, bool)

    if (isinstance(value, int | float)
            and not isinstance(value, bool)):
        value = str(value)

    if not isinstance(value, str):

        if raises is True:
            raise ValueError('value')

        return Empty


    value = strplwr(value)

    if not re_match(VALID_ADGROUP, value):

        if raises is True:
            raise ValueError('value')

        return Empty

    if value.endswith('$'):

        if raises is True:
            raise ValueError('value')

        return Empty


    normal = re_sub(
        VALID_ADGROUP,
        r'\2', value)

    if not 0 < len(normal) <= 64:

        if raises is True:
            raise ValueError('value')

        return Empty

    return value



def get_adhost_str(  # noqa: CFQ004
    value: str | float | None,
    raises: bool = True,
) -> str | EmptyType:
    """
    Return the processed normalized value from the provided.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types.
       Returns empty when invalid and not raising exception.

    :param value: Value that will be processed by function.
    :param raises: Raise exception when value is not valid.
    :returns: Processed normalized value from the provided.
    """

    assert isinstance(raises, bool)

    if (isinstance(value, int | float)
            and not isinstance(value, bool)):
        value = str(value)

    if not isinstance(value, str):

        if raises is True:
            raise ValueError('value')

        return Empty


    value = strplwr(value)

    if not re_match(VALID_ADHOST, value):

        if raises is True:
            raise ValueError('value')

        return Empty


    normal = re_sub(
        VALID_ADHOST,
        r'\2', value)

    if not 0 < len(normal) <= 64:

        if raises is True:
            raise ValueError('value')

        return Empty

    return value



def get_aduser_str(  # noqa: CFQ004
    value: str | float | None,
    raises: bool = True,
) -> str | EmptyType:
    """
    Return the processed normalized value from the provided.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       Assertions are used to help enforce sane value types.
       Returns empty when invalid and not raising exception.

    :param value: Value that will be processed by function.
    :param raises: Raise exception when value is not valid.
    :returns: Processed normalized value from the provided.
    """

    assert isinstance(raises, bool)

    if (isinstance(value, int | float)
            and not isinstance(value, bool)):
        value = str(value)

    if not isinstance(value, str):

        if raises is True:
            raise ValueError('value')

        return Empty


    value = strplwr(value)

    if not re_match(VALID_ADUSER, value):

        if raises is True:
            raise ValueError('value')

        return Empty

    if value.endswith('$'):

        if raises is True:
            raise ValueError('value')

        return Empty


    normal = re_sub(
        VALID_ADUSER,
        r'\2', value)

    if not 0 < len(normal) <= 64:

        if raises is True:
            raise ValueError('value')

        return Empty

    return value
