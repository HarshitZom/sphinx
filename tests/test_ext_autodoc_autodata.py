"""
    test_ext_autodoc_autodata
    ~~~~~~~~~~~~~~~~~~~~~~~~~

    Test the autodoc extension.  This tests mainly the Documenters; the auto
    directives are tested in a test source file translated by test_build.

    :copyright: Copyright 2007-2021 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.
"""

import sys

import pytest

from .test_ext_autodoc import do_autodoc


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_autodata(app):
    actual = do_autodoc(app, 'data', 'target.integer')
    assert list(actual) == [
        '',
        '.. py:data:: integer',
        '   :module: target',
        '   :value: 1',
        '',
        '   documentation for the integer',
        '',
    ]


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_autodata_novalue(app):
    options = {'no-value': True}
    actual = do_autodoc(app, 'data', 'target.integer', options)
    assert list(actual) == [
        '',
        '.. py:data:: integer',
        '   :module: target',
        '',
        '   documentation for the integer',
        '',
    ]


@pytest.mark.skipif(sys.version_info < (3, 6), reason='python 3.6+ is required.')
@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_autodata_typed_variable(app):
    actual = do_autodoc(app, 'data', 'target.typed_vars.attr2')
    assert list(actual) == [
        '',
        '.. py:data:: attr2',
        '   :module: target.typed_vars',
        '   :type: str',
        '',
        '   attr2',
        '',
    ]


@pytest.mark.skipif(sys.version_info < (3, 6), reason='python 3.6+ is required.')
@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_autodata_type_comment(app):
    actual = do_autodoc(app, 'data', 'target.typed_vars.attr3')
    assert list(actual) == [
        '',
        '.. py:data:: attr3',
        '   :module: target.typed_vars',
        '   :type: str',
        "   :value: ''",
        '',
        '   attr3',
        '',
    ]


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_autodata_GenericAlias(app):
    actual = do_autodoc(app, 'data', 'target.genericalias.T')
    if sys.version_info < (3, 7):
        assert list(actual) == [
            '',
            '.. py:data:: T',
            '   :module: target.genericalias',
            '   :value: typing.List[int]',
            '',
            '   A list of int',
            '',
        ]
    else:
        # When a GenericAlias has a docstring, it should only show the docstring
        # and not the "alias of" message
        assert list(actual) == [
            '',
            '.. py:data:: T',
            '   :module: target.genericalias',
            '',
            '   A list of int',
            '',
        ]


@pytest.mark.skipif(sys.version_info < (3, 7), reason='python 3.7+ is required.')
@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_autodata_GenericAlias_no_docstring(app):
    """Test that GenericAlias without a docstring shows 'alias of' message."""
    actual = do_autodoc(app, 'data', 'target.genericalias.C')
    assert list(actual) == [
        '',
        '.. py:data:: C',
        '   :module: target.genericalias',
        '',
        '   alias of :class:`~typing.Callable`\\ [[:class:`int`], :obj:`None`]',
        '',
    ]


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_autodata_NewType(app):
    # NewType with a docstring should only show the docstring, not the "alias of" message
    actual = do_autodoc(app, 'data', 'target.typevar.T6')
    # NewType directive header is suppressed, so no :value: is shown
    assert list(actual) == [
        '',
        '.. py:data:: T6',
        '   :module: target.typevar',
        '',
        '   T6',
        '',
    ]


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_autodata_NewType_no_docstring(app):
    """Test that NewType without a docstring shows 'alias of' message."""
    actual = do_autodoc(app, 'data', 'target.typevar.T8')
    # NewType directive header is suppressed, so no :value: is shown
    assert list(actual) == [
        '',
        '.. py:data:: T8',
        '   :module: target.typevar',
        '',
        '   alias of :class:`str`',
        '',
    ]


@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_autodata_TypeVar(app):
    actual = do_autodoc(app, 'data', 'target.typevar.T1')
    assert list(actual) == [
        '',
        '.. py:data:: T1',
        '   :module: target.typevar',
        '',
        '   T1',
        '',
        "   alias of TypeVar('T1')",
        '',
    ]


@pytest.mark.skipif(sys.version_info < (3, 6), reason='python 3.6+ is required.')
@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_autodata_hide_value(app):
    actual = do_autodoc(app, 'data', 'target.hide_value.SENTINEL1')
    assert list(actual) == [
        '',
        '.. py:data:: SENTINEL1',
        '   :module: target.hide_value',
        '',
        '   docstring',
        '',
        '   :meta hide-value:',
        '',
    ]

    actual = do_autodoc(app, 'data', 'target.hide_value.SENTINEL2')
    assert list(actual) == [
        '',
        '.. py:data:: SENTINEL2',
        '   :module: target.hide_value',
        '',
        '   :meta hide-value:',
        '',
    ]


@pytest.mark.skipif(sys.version_info < (3, 7), reason='python 3.7+ is required.')
@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_autodata_GenericAlias_with_docstring(app):
    """Test that type aliases with docstrings don't show 'alias of' message."""
    actual = do_autodoc(app, 'data', 'target.type_alias_docstrings.ScaffoldOpts')
    assert list(actual) == [
        '',
        '.. py:data:: ScaffoldOpts',
        '   :module: target.type_alias_docstrings',
        '',
        "   Dictionary with PyScaffold's options, see ``pyscaffold.api.create_project``.",
        '   Should be treated as immutable (if required, copy before changing).',
        '',
        '   Please notice some behaviours given by the options **SHOULD** be observed. For example,',
        '   files should be overwritten when the **force** option is ``True``. Similarly when',
        '   **pretend** is ``True``, no operation should be really performed, but any action should',
        '   be logged as if realized.',
        '',
    ]

    actual = do_autodoc(app, 'data', 'target.type_alias_docstrings.FileContents')
    assert list(actual) == [
        '',
        '.. py:data:: FileContents',
        '   :module: target.type_alias_docstrings',
        '',
        '   When the file content is ``None``, the file should not be written to',
        '   disk (empty files are represented by an empty string ``""`` as content).',
        '',
    ]

    actual = do_autodoc(app, 'data', 'target.type_alias_docstrings.FileOp')
    assert list(actual) == [
        '',
        '.. py:data:: FileOp',
        '   :module: target.type_alias_docstrings',
        '',
        '   Signature of functions considered file operations::',
        '',
        '       Callable[[Path, FileContents, ScaffoldOpts], Union[Path, None]]',
        '',
        '   - **path** (:obj:`pathlib.Path`): file path potentially to be written to/changed',
        '     in the disk.',
        '   - **contents** (:obj:`FileContents`): usually a string that represents a text content',
        '     of the file. :obj:`None` indicates the file should not be written.',
        '   - **opts** (:obj:`ScaffoldOpts`): a dict with PyScaffold\'s options.',
        '',
        '   If the file is written (or more generally changed, such as new access permissions),',
        '   by convention they should return the :obj:`file path <pathlib.Path>`.',
        '   If no file was touched, :obj:`None` should be returned. Please notice a **FileOp**',
        '   might return :obj:`None` if a pre-existing file in the disk is not modified.',
        '',
        '   .. note::',
        '       A **FileOp** usually has side effects (e.g. write a file to the disk), see',
        '       :obj:`FileFileContents` and :obj:`ScaffoldOpts` for other conventions.',
        '',
    ]


@pytest.mark.skipif(sys.version_info < (3, 7), reason='python 3.7+ is required.')
@pytest.mark.sphinx('html', testroot='ext-autodoc')
def test_autodata_GenericAlias_without_docstring(app):
    """Test that type aliases without docstrings still show 'alias of' message."""
    actual = do_autodoc(app, 'data', 'target.type_alias_docstrings.SimpleAlias')
    assert list(actual) == [
        '',
        '.. py:data:: SimpleAlias',
        '   :module: target.type_alias_docstrings',
        '',
        '   alias of :class:`~typing.Dict`\\ [:class:`str`, :class:`int`]',
        '',
    ]
