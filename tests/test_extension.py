"""
    test_extension
    ~~~~~~~~~~~~~~

    Test the sphinx.extension module.

    :copyright: Copyright 2007-2021 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.
"""

from unittest.mock import Mock

import pytest

from sphinx.errors import VersionRequirementError
from sphinx.extension import Extension, verify_needs_extensions


def test_needs_extensions_less_than_required():
    """Test that extensions with version less than required raise error."""
    app = Mock()
    app.extensions = {
        'test_extension': Extension('test_extension', Mock(), version='0.4')
    }

    config = Mock()
    config.needs_extensions = {'test_extension': '0.5'}

    # This should raise an error because 0.4 < 0.5
    with pytest.raises(VersionRequirementError) as excinfo:
        verify_needs_extensions(app, config)

    assert 'test_extension' in str(excinfo.value)
    assert '0.5' in str(excinfo.value)
    assert '0.4' in str(excinfo.value)


def test_needs_extensions_double_digit_versions():
    """Test that version comparison works correctly with double-digit version numbers.

    This is the main test for the bug fix: '0.6' < '0.10' when compared as versions,
    but '0.6' > '0.10' when compared as strings.
    """
    app = Mock()
    app.extensions = {
        'test_extension': Extension('test_extension', Mock(), version='0.10.0')
    }

    config = Mock()
    config.needs_extensions = {'test_extension': '0.6'}

    # This should NOT raise an error because 0.10.0 > 0.6
    verify_needs_extensions(app, config)  # Should pass without exception


def test_needs_extensions_double_digit_required():
    """Test that requiring double-digit versions works correctly."""
    app = Mock()
    app.extensions = {
        'test_extension': Extension('test_extension', Mock(), version='0.9.0')
    }

    config = Mock()
    config.needs_extensions = {'test_extension': '0.10'}

    # This SHOULD raise an error because 0.9.0 < 0.10
    with pytest.raises(VersionRequirementError) as excinfo:
        verify_needs_extensions(app, config)

    assert 'test_extension' in str(excinfo.value)
    assert '0.10' in str(excinfo.value)
    assert '0.9.0' in str(excinfo.value)


def test_needs_extensions_exact_version():
    """Test that exact version match works."""
    app = Mock()
    app.extensions = {
        'test_extension': Extension('test_extension', Mock(), version='1.0')
    }

    config = Mock()
    config.needs_extensions = {'test_extension': '1.0'}

    # This should NOT raise an error because 1.0 == 1.0
    verify_needs_extensions(app, config)  # Should pass without exception


def test_needs_extensions_higher_version():
    """Test that higher versions than required are accepted."""
    app = Mock()
    app.extensions = {
        'test_extension': Extension('test_extension', Mock(), version='2.0')
    }

    config = Mock()
    config.needs_extensions = {'test_extension': '1.0'}

    # This should NOT raise an error because 2.0 > 1.0
    verify_needs_extensions(app, config)  # Should pass without exception


def test_needs_extensions_unknown_version():
    """Test that 'unknown version' always raises error."""
    app = Mock()
    app.extensions = {
        'test_extension': Extension('test_extension', Mock(), version='unknown version')
    }

    config = Mock()
    config.needs_extensions = {'test_extension': '1.0'}

    # This SHOULD raise an error because version is unknown
    with pytest.raises(VersionRequirementError) as excinfo:
        verify_needs_extensions(app, config)

    assert 'test_extension' in str(excinfo.value)
    assert '1.0' in str(excinfo.value)
    assert 'unknown version' in str(excinfo.value)


def test_needs_extensions_missing_extension(caplog):
    """Test that missing extensions generate warning but don't raise error."""
    app = Mock()
    app.extensions = {}

    config = Mock()
    config.needs_extensions = {'missing_extension': '1.0'}

    # Should not raise, but should log a warning
    verify_needs_extensions(app, config)

    # Check that a warning was issued
    assert 'missing_extension' in caplog.text


def test_needs_extensions_none():
    """Test that None needs_extensions is handled correctly."""
    app = Mock()
    app.extensions = {}

    config = Mock()
    config.needs_extensions = None

    # Should not raise and should return early
    verify_needs_extensions(app, config)  # Should pass without exception


def test_needs_extensions_semver_versions():
    """Test that semantic versioning works correctly."""
    app = Mock()
    app.extensions = {
        'test_extension': Extension('test_extension', Mock(), version='1.2.4')
    }

    config = Mock()
    config.needs_extensions = {'test_extension': '1.2.3'}

    # This should NOT raise an error because 1.2.4 > 1.2.3
    verify_needs_extensions(app, config)  # Should pass without exception


def test_needs_extensions_semver_fail():
    """Test that semantic versioning comparison works for failures."""
    app = Mock()
    app.extensions = {
        'test_extension': Extension('test_extension', Mock(), version='1.9.9')
    }

    config = Mock()
    config.needs_extensions = {'test_extension': '2.0.0'}

    # This SHOULD raise an error because 1.9.9 < 2.0.0
    with pytest.raises(VersionRequirementError) as excinfo:
        verify_needs_extensions(app, config)

    assert 'test_extension' in str(excinfo.value)
    assert '2.0.0' in str(excinfo.value)
    assert '1.9.9' in str(excinfo.value)


def test_needs_extensions_invalid_version_format():
    """Test that invalid version formats fall back to string comparison."""
    app = Mock()
    app.extensions = {
        'test_extension': Extension('test_extension', Mock(), version='another-invalid')
    }

    config = Mock()
    config.needs_extensions = {'test_extension': 'invalid-version'}

    # This should use string comparison as fallback
    # 'invalid-version' > 'another-invalid' as strings (i > a)
    with pytest.raises(VersionRequirementError):
        verify_needs_extensions(app, config)


def test_needs_extensions_invalid_version_format_pass():
    """Test that invalid version formats fall back to string comparison when passing."""
    app = Mock()
    app.extensions = {
        'test_extension': Extension('test_extension', Mock(), version='z-version')
    }

    config = Mock()
    config.needs_extensions = {'test_extension': 'a-version'}

    # This should use string comparison as fallback
    # 'z-version' > 'a-version' as strings, so it should pass
    verify_needs_extensions(app, config)  # Should pass without exception


def test_needs_extensions_major_version_bump():
    """Test that major version bump is detected correctly."""
    app = Mock()
    app.extensions = {
        'test_extension': Extension('test_extension', Mock(), version='2.0.0')
    }

    config = Mock()
    config.needs_extensions = {'test_extension': '1.9.9'}

    # This should NOT raise an error because 2.0.0 > 1.9.9
    verify_needs_extensions(app, config)  # Should pass without exception


def test_needs_extensions_patch_version():
    """Test that patch version comparison works correctly."""
    app = Mock()
    app.extensions = {
        'test_extension': Extension('test_extension', Mock(), version='1.0.1')
    }

    config = Mock()
    config.needs_extensions = {'test_extension': '1.0.0'}

    # This should NOT raise an error because 1.0.1 > 1.0.0
    verify_needs_extensions(app, config)  # Should pass without exception
