"""
Functions and routines associated with Enasis Network Common Library.

This file is part of Enasis Network software eco-system. Distribution
is permitted, for more information consult the project license file.
"""



from contextlib import suppress
from ipaddress import IPv4Address
from ipaddress import IPv6Address
from ipaddress import ip_address
from re import compile
from re import match as re_match
from re import sub as re_sub
from typing import Optional

from netaddr import IPAddress
from netaddr import IPNetwork

from ..types.empty import Empty
from ..types.empty import EmptyType
from ..types.strings import strplwr



VALID_MAC = compile(
    r'^((([a-fA-F\d]{2})'
    r'(:|\-|\.)?){5}'
    r'[a-fA-F\d]{2})$')

VALID_CONNECT = compile(
    r'^[a-zA-Z\d\-_\.]+'
    r'(?::\d{1,5})?$')

VALID_SOCKET = compile(
    r'^unix:\/\/[a-zA-Z\d\-_\.\/]+$')



class Network:
    """
    Convert the network into the various supported formats.

    :param source: Network IPv4 or IPv6 network or address.
    """

    __source: IPNetwork
    __object: IPv4Address | IPv6Address


    def __init__(
        self,
        source: str,
    ) -> None:
        """
        Initialize instance for class using provided parameters.
        """

        if isinstance(source, str):
            source = strplwr(source)

        self.__source = (
            IPNetwork(source))

        address = self.address

        self.__object = (
            ip_address(address))


    def __repr__(
        self,
    ) -> str:
        """
        Built-in method for representing the values for instance.

        :returns: String representation for values from instance.
        """

        return f"Network('{self.address_cidr}')"


    def __hash__(
        self,
    ) -> int:
        """
        Built-in method used when performing hashing operations.

        :returns: Integer hash value for the internal reference.
        """

        return hash(self.__source)


    def __str__(
        self,
    ) -> str:
        """
        Built-in method for representing the values for instance.

        :returns: String representation for values from instance.
        """

        return self.address_cidr


    def __eq__(
        self,
        other: object,  # pylint: disable=E0601
    ) -> bool:
        """
        Built-in method for comparing this instance with another.

        :param other: Other value being compared with instance.
        :returns: Boolean indicating outcome from the operation.
        """

        source = self.__source

        if isinstance(other, str):
            other = strplwr(other)

        with suppress(Exception):

            other = IPNetwork(str(other))

            return source == other

        return False


    def __ne__(
        self,
        other: object,
    ) -> bool:
        """
        Built-in method for comparing this instance with another.

        :param other: Other value being compared with instance.
        :returns: Boolean indicating outcome from the operation.
        """

        return not self.__eq__(other)


    @property
    def source(
        self,
    ) -> IPNetwork:
        """
        Return the value for the attribute from class instance.

        :returns: Value for the attribute from class instance.
        """

        return self.__source


    @property
    def object(
        self,
    ) -> IPv4Address | IPv6Address:
        """
        Return the value for the attribute from class instance.

        :returns: Value for the attribute from class instance.
        """

        return self.__object


    @property
    def version(
        self,
    ) -> int:
        """
        Return the value for the attribute from class instance.

        :returns: Value for the attribute from class instance.
        """

        return self.__source.version


    @property
    def cidr(
        self,
    ) -> int:
        """
        Return the value for the attribute from class instance.

        :returns: Value for the attribute from class instance.
        """

        source = self.__source

        return source.prefixlen


    @property
    def address(
        self,
    ) -> str:
        """
        Return the value for the attribute from class instance.

        :returns: Value for the attribute from class instance.
        """

        source = self.__source

        return str(source.ip)


    @property
    def address_cidr(
        self,
    ) -> str:
        """
        Return the value for the attribute from class instance.

        :returns: Value for the attribute from class instance.
        """

        address = self.address

        return f'{address}/{self.cidr}'


    @property
    def address_host(
        self,
    ) -> str:
        """
        Return the value for the attribute from class instance.

        :returns: Value for the attribute from class instance.
        """

        address = self.address

        prefix = (
            128
            if self.version == 6
            else 32)

        return f'{address}/{prefix}'


    @property
    def network(
        self,
    ) -> str:
        """
        Return the value for the attribute from class instance.

        :returns: Value for the attribute from class instance.
        """

        source = self.__source

        return str(source.network)


    @property
    def network_cidr(
        self,
    ) -> str:
        """
        Return the value for the attribute from class instance.

        :returns: Value for the attribute from class instance.
        """

        network = self.network

        return f'{network}/{self.cidr}'


    @property
    def broadcast(
        self,
    ) -> Optional[str]:
        """
        Return the value for the attribute from class instance.

        :returns: Value for the attribute from class instance.
        """

        source = self.__source

        address = source.broadcast

        if address is None:
            return None

        return str(address)


    @property
    def padded(
        self,
    ) -> str:
        """
        Return the value for the attribute from class instance.

        :returns: Value for the attribute from class instance.
        """

        if self.version != 4:
            raise ValueError('version')

        address = self.address

        octets = address.split('.')

        pads = [
            x.zfill(3)
            for x in octets]

        return '.'.join(pads)


    @property
    def reverse(
        self,
    ) -> str:
        """
        Return the value for the attribute from class instance.

        :returns: Value for the attribute from class instance.
        """

        if self.version != 4:
            raise ValueError('version')


        address = self.address

        octets = address.split('.')

        reverse = list(reversed(octets))

        return '.'.join(reverse)


    @property
    def hwaddr(
        self,
    ) -> str:
        """
        Return the value for the attribute from class instance.

        :returns: Value for the attribute from class instance.
        """

        if self.version != 4:
            raise ValueError('version')

        padded = self.padded

        nodots = (
            padded
            .replace('.', ''))

        ranged = range(
            0, len(nodots), 2)

        pairs = [
            nodots[x:x + 2]
            for x in ranged]

        return '-'.join(pairs)


    @property
    def netmask(
        self,
    ) -> str:
        """
        Return the value for the attribute from class instance.

        :returns: Value for the attribute from class instance.
        """

        source = self.__source

        return str(source.netmask)


    @property
    def ispublic(
        self,
    ) -> bool:
        """
        Return the boolean indicating whether instance is state.
        """

        return (
            self.object.is_global
            and not self.isreserved
            and not self.isunspecified)


    @property
    def isprivate(
        self,
    ) -> bool:
        """
        Return the boolean indicating whether instance is state.

        .. note::
           Deliberately narrow, so that public, private, and the
           link local states form a partition with a remainder.
        """

        return (
            self.object.is_private
            and not self.islocalhost
            and not self.islinklocal
            and not self.isreserved
            and not self.isunspecified)


    @property
    def islinklocal(
        self,
    ) -> bool:
        """
        Return the boolean indicating whether instance is state.
        """

        return self.object.is_link_local


    @property
    def islocalhost(
        self,
    ) -> bool:
        """
        Return the boolean indicating whether instance is state.
        """

        return self.object.is_loopback


    @property
    def ismulticast(
        self,
    ) -> bool:
        """
        Return the boolean indicating whether instance is state.
        """

        return self.object.is_multicast


    @property
    def isreserved(
        self,
    ) -> bool:
        """
        Return the boolean indicating whether instance is state.
        """

        return self.object.is_reserved


    @property
    def isunspecified(
        self,
    ) -> bool:
        """
        Return the boolean indicating whether instance is state.
        """

        return self.object.is_unspecified



def insubnet_ip(
    address: str,
    networks: str | list[str] | tuple[str, ...],
) -> bool:
    """
    Return the boolean indicating address is in the network.

    :param address: Provided address to find in the network.
    :param network: Networks which values can be within any.
    :returns: Boolean indicating address is in the network.
    """

    if isinstance(networks, str):
        networks = [networks]

    networks = list(networks)

    if not isvalid_ip(address):
        raise ValueError('address')

    _parsed = get_ip_str(address)

    assert isinstance(_parsed, str)

    naddr = Network(_parsed)

    if (naddr.version == 4
            and naddr.cidr == 32):
        _parsed = naddr.address

    if (naddr.version == 6
            and naddr.cidr == 128):
        _parsed = naddr.address

    parsed = IPAddress(_parsed)

    return any(
        parsed in IPNetwork(x)
        for x in networks)



def isvalid_ip(
    value: str | float | Network | None,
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

    returned = get_ip_str(
        value, False)

    return returned is not Empty



def isvalid_ipv4(
    value: str | float | Network | None,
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

    returned = get_ipv4_str(
        value, False)

    return returned is not Empty



def isvalid_ipv6(
    value: str | float | Network | None,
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

    returned = get_ipv6_str(
        value, False)

    return returned is not Empty



def isvalid_cidr(
    value: str | float | Network | None,
) -> bool:
    """
    Return the boolean indicating whether the value is valid.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       It indicates when the related get function will work.

    :param value: Value that will be validated by function.
    :returns: Boolean indicating whether the value is valid.
    """

    returned = get_cidr_str(
        value, False)

    return returned is not Empty



def isunspecified_ip(
    value: str | float | Network | None,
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

    if isinstance(value, bool):
        return False

    if isinstance(value, Network):
        value = str(value)

    value = strplwr(value)

    naddr = None

    with suppress(Exception):
        naddr = Network(value)

    return (
        naddr is not None
        and naddr.isunspecified)



def isvalid_mac(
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

    returned = get_mac_str(
        value, False)

    return returned is not Empty



def isvalid_port(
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

    returned = get_port_int(
        value, False)

    return returned is not Empty



def isvalid_connect(
    value: str | float | None,
) -> bool:
    """
    Return the boolean indicating whether the value is valid.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       It indicates when the related get function will work.

    :param value: Value that will be validated by function.
    :returns: Boolean indicating whether the value is valid.
    """

    returned = get_connect_str(
        value, False)

    return returned is not Empty



def isvalid_socket(
    value: str | float | None,
) -> bool:
    """
    Return the boolean indicating whether the value is valid.

    .. note::
       Function is forgiving, for use in Jinja2 statements.
       It indicates when the related get function will work.

    :param value: Value that will be validated by function.
    :returns: Boolean indicating whether the value is valid.
    """

    returned = get_socket_str(
        value, False)

    return returned is not Empty



def get_ip_str(
    value: str | float | Network | None,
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

    if isinstance(value, Network):
        value = str(value)

    returned = get_ipv4_str(
        value, False)

    if returned is not Empty:
        return returned

    returned = get_ipv6_str(
        value, False)

    if returned is not Empty:
        return returned

    if raises is True:
        raise ValueError('value')

    return Empty



def get_ipv4_str(
    value: str | float | Network | None,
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

    if isinstance(value, Network):
        value = str(value)

    if not isinstance(value, str):

        if raises is True:
            raise ValueError('value')

        return Empty

    value = strplwr(value)

    value = value.removeprefix(':ffff:')

    naddr: Optional[Network] = None

    with suppress(Exception):
        naddr = Network(value)

    if (naddr is None
            or naddr.version != 4
            or naddr.isunspecified):

        if raises is True:
            raise ValueError('value')

        return Empty

    return value



def get_ipv6_str(
    value: str | float | Network | None,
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

    if isinstance(value, Network):
        value = str(value)

    if not isinstance(value, str):

        if raises is True:
            raise ValueError('value')

        return Empty

    value = strplwr(value)

    naddr: Optional[Network] = None

    with suppress(Exception):
        naddr = Network(value)

    if (naddr is None
            or naddr.version != 6
            or naddr.isunspecified):

        if raises is True:
            raise ValueError('value')

        return Empty

    return value



def get_cidr_str(
    value: str | float | Network | None,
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

    returned = get_ip_str(
        value, False)

    if (isinstance(returned, str)
            and '/' in returned):

        network = Network(returned)

        cidrs = (
            network.address_cidr,
            network.network_cidr)

        if cidrs[0] != cidrs[1]:
            returned = Empty

    else:
        returned = Empty

    if returned is Empty:

        if raises is True:
            raise ValueError('value')

        return Empty

    return returned



def get_mac_str(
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

    value = re_sub(
        r':|\-|\.',
        '', value)

    ranged = range(
        0, len(value), 2)

    value = '-'.join([
        value[x:x + 2]
        for x in ranged])

    match = re_match(
        VALID_MAC, value)

    if match is None:

        if raises is True:
            raise ValueError('value')

        return Empty

    return value



def get_port_int(
    value: str | float | None,
    raises: bool = True,
) -> int | EmptyType:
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

    if isinstance(value, str):

        with suppress(Exception):
            value = int(value)

    if (not isinstance(value, int)
            or isinstance(value, bool)):

        if raises is True:
            raise ValueError('value')

        return Empty

    if not 0 <= value <= 65535:

        if raises is True:
            raise ValueError('value')

        return Empty

    return value



def get_connect_str(
    value: str | float | None,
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

    if not isinstance(value, str):

        if raises is True:
            raise ValueError('value')

        return Empty

    value = strplwr(value)

    match = re_match(
        VALID_CONNECT, value)

    port = (
        value
        .partition(':')
        [2])

    number = (
        get_port_int(port, False)
        if port else 0)

    if (match is None
            or number is Empty):

        if raises is True:
            raise ValueError('value')

        return Empty

    return value



def get_socket_str(
    value: str | float | None,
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

    if not isinstance(value, str):

        if raises is True:
            raise ValueError('value')

        return Empty

    value = value.strip()

    match = re_match(
        VALID_SOCKET, value)

    if match is None:

        if raises is True:
            raise ValueError('value')

        return Empty

    return value
