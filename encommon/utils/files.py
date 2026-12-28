"""
Functions and routines associated with Enasis Network Common Library.

This file is part of Enasis Network software eco-system. Distribution
is permitted, for more information consult the project license file.
"""



from gzip import open as gzip_open
from pathlib import Path



def read_text(
    path: str | Path,
) -> str:
    """
    Read the text content from within the provided file path.

    .. testsetup::
       >>> tmpdir = getfixture('tmpdir')
       >>> path = Path(f'{tmpdir}/text.txt')

    Example
    -------
    >>> path.exists()
    False
    >>> save_text(path, 'foo')
    >>> read_text(path)
    'foo'

    :param path: Complete or relative path to the text file.
    :returns: Text content that was read from the file path.
    """

    path = Path(path).resolve()

    if path.suffix == '.gz':
        with gzip_open(
            filename=path,
            mode='rt',
            encoding='utf-8',
        ) as file:
            return file.read()

    return path.read_text(
        encoding='utf-8')



def save_text(
    path: str | Path,
    content: str,
) -> None:
    """
    Save the provided text content to the provided file path.

    .. testsetup::
       >>> tmpdir = getfixture('tmpdir')
       >>> path = Path(f'{tmpdir}/text.txt')

    Example
    -------
    >>> path.exists()
    False
    >>> save_text(path, 'foo')
    >>> read_text(path)
    'foo'

    :param path: Complete or relative path to the text file.
    :param content: Content that will be written to the file.
    :returns: Text content that was read from the file path.
    """

    path = Path(path).resolve()

    if path.suffix == '.gz':
        with gzip_open(
            filename=path,
            mode='wt',
            encoding='utf-8',
        ) as file:
            file.write(content)

    else:
        path.write_text(
            data=content,
            encoding='utf-8')



def append_text(
    path: str | Path,
    content: str,
) -> None:
    """
    Append the provided text content into provided file path.

    .. testsetup::
       >>> tmpdir = getfixture('tmpdir')
       >>> path = Path(f'{tmpdir}/text.txt')

    Example
    -------
    >>> path.exists()
    False
    >>> append_text(path, 'foo')
    >>> append_text(path, 'foo')
    >>> read_text(path)
    'foofoo'

    :param path: Complete or relative path to the text file.
    :param content: Content that will be written to the file.
    """

    path = Path(path).resolve()

    if path.suffix == '.gz':
        with gzip_open(
            filename=path,
            mode='at',
            encoding='utf-8',
        ) as file:
            file.write(f'{content}')

    else:
        with path.open(
            mode='a',
            encoding='utf-8',
        ) as file:
            file.write(f'{content}')
