"""
Functions and routines associated with Enasis Network Common Library.

This file is part of Enasis Network software eco-system. Distribution
is permitted, for more information consult the project license file.
"""



from ast import literal_eval as leval
from collections.abc import Callable
from contextlib import suppress
from copy import copy
from copy import deepcopy
from re import DOTALL
from re import findall as re_findall
from re import match as re_match
from typing import Any
from typing import Optional

from jinja2 import Environment
from jinja2 import StrictUndefined

from .domain import get_addn_str
from .domain import get_addom_str
from .domain import get_adgroup_str
from .domain import get_adhost_str
from .domain import get_aduser_str
from .domain import get_dns_str
from .domain import get_email_str
from .domain import get_fqdn_str
from .domain import get_group_str
from .domain import get_host_str
from .domain import get_user_str
from .domain import isvalid_addn
from .domain import isvalid_addom
from .domain import isvalid_adgroup
from .domain import isvalid_adhost
from .domain import isvalid_aduser
from .domain import isvalid_dns
from .domain import isvalid_email
from .domain import isvalid_fqdn
from .domain import isvalid_group
from .domain import isvalid_host
from .domain import isvalid_user
from .network import Network
from .network import get_cidr_str
from .network import get_connect_str
from .network import get_ip_str
from .network import get_ipv4_str
from .network import get_ipv6_str
from .network import get_mac_str
from .network import get_port_int
from .network import get_socket_str
from .network import insubnet_ip
from .network import isunspecified_ip
from .network import isvalid_cidr
from .network import isvalid_connect
from .network import isvalid_ip
from .network import isvalid_ipv4
from .network import isvalid_ipv6
from .network import isvalid_mac
from .network import isvalid_port
from .network import isvalid_socket
from .pattern import get_hex_str
from .pattern import get_uuid_str
from .pattern import isvalid_hex
from .pattern import isvalid_uuid
from .. import PROJECT
from .. import WORKSPACE
from ..crypts.hashes import Hashes
from ..times.duration import Duration
from ..times.time import Time
from ..times.unitime import unitime
from ..types.dicts import merge_dicts
from ..types.dicts import sort_dict
from ..types.lists import dedup_list
from ..types.lists import fuzzy_list
from ..types.lists import inlist
from ..types.strings import hasstr
from ..types.strings import instr
from ..types.strings import rplstr
from ..types.strings import strplwr
from ..types.types import DictStrAny
from ..utils.match import fuzz_match
from ..utils.match import rgxp_match



FILTER = Callable[..., Any]
FILTERS = dict[str, FILTER]

JINJA2 = (
    r'(\{\{.+?\}\})|'
    r'(\{\%.+?\%\})')

LITERAL = (
    r'^((\{([^\{%].+?)?\})|(\[(.+?|)\])'
    '|True|False|None|'
    r'(\-?([1-9]\d*|0)(\.\d+)?))$')



DEFAULT_STATICS: DictStrAny = {

    # sacommon locations
    'WORKSPACE': str(WORKSPACE),
    'PROJECT': str(PROJECT)}



DEFAULT_FILTERS: FILTERS = {

    # Python builtins
    'all': all,
    'any': any,
    'copy': copy,
    'deepcopy': deepcopy,

    # sacommon.times
    'Duration': Duration,
    'Time': Time,

    # sacommon.crypts
    'Hashes': Hashes,

    # sacommon.parse
    'Network': Network,
    'isvalid_dns': isvalid_dns,
    'isvalid_fqdn': isvalid_fqdn,
    'isvalid_host': isvalid_host,
    'isvalid_user': isvalid_user,
    'isvalid_email': isvalid_email,
    'isvalid_group': isvalid_group,
    'isvalid_addn': isvalid_addn,
    'isvalid_addom': isvalid_addom,
    'isvalid_adhost': isvalid_adhost,
    'isvalid_aduser': isvalid_aduser,
    'isvalid_adgroup': isvalid_adgroup,
    'get_dns_str': get_dns_str,
    'get_fqdn_str': get_fqdn_str,
    'get_host_str': get_host_str,
    'get_user_str': get_user_str,
    'get_email_str': get_email_str,
    'get_group_str': get_group_str,
    'get_addn_str': get_addn_str,
    'get_addom_str': get_addom_str,
    'get_adgroup_str': get_adgroup_str,
    'get_adhost_str': get_adhost_str,
    'get_aduser_str': get_aduser_str,
    'insubnet_ip': insubnet_ip,
    'isvalid_ip': isvalid_ip,
    'isvalid_ipv4': isvalid_ipv4,
    'isvalid_ipv6': isvalid_ipv6,
    'isvalid_cidr': isvalid_cidr,
    'isunspecified_ip': isunspecified_ip,
    'isvalid_mac': isvalid_mac,
    'isvalid_port': isvalid_port,
    'isvalid_connect': isvalid_connect,
    'isvalid_socket': isvalid_socket,
    'get_ip_str': get_ip_str,
    'get_ipv4_str': get_ipv4_str,
    'get_ipv6_str': get_ipv6_str,
    'get_cidr_str': get_cidr_str,
    'get_mac_str': get_mac_str,
    'get_port_int': get_port_int,
    'get_connect_str': get_connect_str,
    'get_socket_str': get_socket_str,
    'isvalid_hex': isvalid_hex,
    'isvalid_uuid': isvalid_uuid,
    'get_hex_str': get_hex_str,
    'get_uuid_str': get_uuid_str,

    # sacommon.times
    'unitime': unitime,

    # sacommon.types
    'strplwr': strplwr,
    'hasstr': hasstr,
    'instr': instr,
    'inlist': inlist,
    'rplstr': rplstr,
    'dedup_list': dedup_list,
    'fuzzy_list': fuzzy_list,
    'merge_dicts': merge_dicts,
    'sort_dict': sort_dict,

    # sacommon.utils
    'fuzz_match': fuzz_match,
    'rgxp_match': rgxp_match}



class Jinja2:
    """
    Parse the provided input and intelligently return value.

    Example
    -------
    >>> jinja2 = Jinja2()
    >>> jinja2.parse('{{ 0 | Time }}')
    '1970-01-01T00:00:00.000000+0000'

    :param statics: Additional values available for parsing.
    :param filters: Additional filter functions for parsing.
    """

    __statics: DictStrAny
    __filters: FILTERS

    __jinjenv: Environment


    def __init__(
        self,
        statics: Optional[DictStrAny] = None,
        filters: Optional[FILTERS] = None,
    ) -> None:
        """
        Initialize instance for class using provided parameters.
        """

        statics = dict(statics or {})
        filters = dict(filters or {})

        sitems = DEFAULT_STATICS.items()

        for key, static in sitems:
            statics[key] = static

        fitems = DEFAULT_FILTERS.items()

        for key, filter in fitems:
            filters[key] = filter

        self.__statics = statics
        self.__filters = filters

        jinjenv = Environment(
            auto_reload=False,
            autoescape=False,
            cache_size=0,
            extensions=[
                'jinja2.ext.i18n',
                'jinja2.ext.loopcontrols',
                'jinja2.ext.do'],
            keep_trailing_newline=False,
            lstrip_blocks=False,
            newline_sequence='\n',
            optimized=True,
            trim_blocks=False,
            undefined=StrictUndefined)

        jinjenv.filters |= filters

        self.__jinjenv = jinjenv


    @property
    def statics(
        self,
    ) -> DictStrAny:
        """
        Return the value for the attribute from class instance.

        :returns: Value for the attribute from class instance.
        """

        return dict(self.__statics)


    @property
    def filters(
        self,
    ) -> FILTERS:
        """
        Return the value for the attribute from class instance.

        :returns: Value for the attribute from class instance.
        """

        return dict(self.__filters)


    @property
    def jinjenv(
        self,
    ) -> Environment:
        """
        Return the value for the attribute from class instance.

        :returns: Value for the attribute from class instance.
        """

        return self.__jinjenv


    def parser(
        self,
        value: str,
        statics: Optional[DictStrAny] = None,
    ) -> Any:
        """
        Return the provided input using the Jinja2 environment.

        :param value: Input that will be processed and returned.
        :param statics: Additional values available for parsing.
        :returns: Provided input using the Jinja2 environment.
        """

        statics = (
            dict(statics or {})
            | self.__statics)

        parser = (
            self.__jinjenv
            .from_string)

        rendered = (
            parser(value)
            .render(**statics))

        return rendered


    def parse(  # noqa: CFQ004
        self,
        value: Any,
        statics: Optional[DictStrAny] = None,
        literal: bool = True,
    ) -> Any:
        """
        Return the provided input using the Jinja2 environment.

        :param value: Input that will be processed and returned.
        :param statics: Additional values available for parsing.
        :param literal: Determine if Python objects are evaled.
        :returns: Provided input using the Jinja2 environment.
        """


        def _final(  # noqa: CFQ004
            value: Any,
        ) -> Any:

            if literal is False:
                return value

            match = re_match(
                LITERAL, str(value))

            if match is None:
                return value

            with suppress(Exception):
                return leval(value)

            return value


        def _parse(
            value: Any,
        ) -> Any:

            return self.parse(
                value,
                statics, literal)


        def _parser(
            value: Any,
        ) -> Any:

            parsed = self.parser(
                value, statics)

            return _final(parsed)


        def _found(
            value: Any,
        ) -> list[Any]:

            value = str(value)

            return re_findall(
                JINJA2, value, DOTALL)


        if not len(_found(value)):
            return _final(value)


        with suppress(Exception):
            value = _final(value)


        if isinstance(value, dict):

            value = dict(value)

            items = value.items()

            for key, _value in items:

                _value = _parse(_value)

                value[key] = _value


        elif isinstance(value, list):

            value = list(value)

            values = enumerate(value)

            for idx, _value in values:

                _value = _parse(_value)

                value[idx] = _value


        elif value is not None:
            value = _parser(value)


        return value


    def set_static(
        self,
        key: str,
        value: Optional[Any] = None,
    ) -> None:
        """
        Simply add the provided static into internal reference.

        :param key: Where item will be inserted into reference.
        :param value: Item that will be inserted into internal.
        """

        statics = self.__statics

        if value is None:

            if key in statics:
                del statics[key]

            return

        statics[key] = value


    def set_filter(
        self,
        key: str,
        value: Optional[FILTER] = None,
    ) -> None:
        """
        Simply add the provided filter into internal reference.

        :param key: Where item will be inserted into reference.
        :param value: Item that will be inserted into internal.
        """

        jinjenv = self.__jinjenv

        filters = jinjenv.filters

        if value is None:

            if key in filters:
                del filters[key]

            return

        filters[key] = value
