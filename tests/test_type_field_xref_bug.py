"""
Test for the bug fix: :type: and :rtype: giving false ambiguous class lookup warnings

This tests that implicit xrefs created by :type: and :rtype: fields use the
same lookup logic as explicit :py:class: roles, resolving names in the current
module context instead of searching globally.

Bug report: https://github.com/sphinx-doc/sphinx/issues/XXXX
"""

import pytest
from sphinx.addnodes import pending_xref
from sphinx.domains.python import PythonDomain
from sphinx.testing.restructuredtext import parse
from unittest.mock import Mock


def test_process_field_xref_sets_context():
    """Test that process_field_xref sets module and class context."""
    from sphinx.environment import BuildEnvironment

    # Create a mock environment
    env = Mock(spec=BuildEnvironment)
    env.ref_context = {
        'py:module': 'mod.submod',
        'py:class': 'MyClass'
    }
    env.domaindata = {}
    env.docname = 'test'

    # Create a PythonDomain instance
    domain = PythonDomain(env)

    # Create a pending_xref node (like those created by type fields)
    pnode = pending_xref('', refdomain='py', reftype='class', reftarget='A')

    # Initially, the node has no context
    assert pnode.get('py:module') is None
    assert pnode.get('py:class') is None

    # Call process_field_xref
    domain.process_field_xref(pnode)

    # Now it should have the context from the environment
    assert pnode.get('py:module') == 'mod.submod'
    assert pnode.get('py:class') == 'MyClass'


def test_type_fields_have_module_context(app):
    """
    Test that :param: and :rtype: fields create xrefs with module context.

    This ensures that when you're in mod.submod module context and reference
    'A', it should prefer mod.submod.A over mod.A, just like explicit
    :py:class:`A` references do.
    """
    text = (".. py:class:: mod.A\n"
            "\n"
            ".. py:class:: mod.submod.A\n"
            "\n"
            ".. py:currentmodule:: mod.submod\n"
            "\n"
            ".. py:function:: f()\n"
            "\n"
            "   :param A a:\n"
            "   :rtype: A\n")
    doctree = parse(app, text)

    # Find all pending_xref nodes
    xrefs = list(doctree.traverse(pending_xref))

    # Filter to get only the class xrefs (from type fields)
    class_xrefs = [xref for xref in xrefs if xref.get('reftype') == 'class']

    # There should be 2 class xrefs (one from :param:, one from :rtype:)
    assert len(class_xrefs) == 2

    # Both should have module context set to 'mod.submod'
    for xref in class_xrefs:
        assert xref.get('py:module') == 'mod.submod', \
            f"Expected py:module='mod.submod', got '{xref.get('py:module')}'"
        assert xref.get('reftarget') == 'A'
        # They should also have refspecific=True for proper scoped lookup
        assert xref.get('refspecific') is True
