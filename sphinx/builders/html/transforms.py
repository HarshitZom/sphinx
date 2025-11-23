"""
    sphinx.builders.html.transforms
    ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

    Transforms for HTML builder.

    :copyright: Copyright 2007-2020 by the Sphinx team, see AUTHORS.
    :license: BSD, see LICENSE for details.
"""

import re
from typing import Any, Dict

from docutils import nodes

from sphinx.application import Sphinx
from sphinx.transforms.post_transforms import SphinxPostTransform
from sphinx.util.nodes import NodeMatcher


class KeyboardTransform(SphinxPostTransform):
    """Transform :kbd: role to more detailed form.

    Before::

        <literal class="kbd">
            Control-x

    After::

        <literal class="kbd">
            <literal class="kbd">
                Control
            -
            <literal class="kbd">
                x
    """
    default_priority = 400
    builders = ('html',)
    pattern = re.compile(r'(-|\+|\^|\s+)')
    # Compound separators: at least one non-separator followed by separator followed by more content
    compound_separators = re.compile(r'(?<=.)([-+^])(?=.)')

    def run(self, **kwargs: Any) -> None:
        matcher = NodeMatcher(nodes.literal, classes=["kbd"])
        for node in self.document.traverse(matcher):  # type: nodes.literal
            text = node[-1].astext()
            parts = self._parse_compound_keys(text)
            if len(parts) == 1:
                continue

            node.pop()
            while parts:
                key = parts.pop(0)
                node += nodes.literal('', key, classes=["kbd"])

                try:
                    # key separator (ex. -, +, ^)
                    sep = parts.pop(0)
                    node += nodes.Text(sep)
                except IndexError:
                    pass

    def _parse_compound_keys(self, text: str) -> list:
        """Parse keyboard input text into keys and separators.

        This method distinguishes between separator characters (-, +, ^) used
        to separate compound keys and those same characters used as actual
        key names.

        Examples:
            'Control-x' -> ['Control', '-', 'x']
            '-' -> ['-']
            '+' -> ['+']
            'Shift-+' -> ['Shift', '-', '+']
            'Ctrl--' -> ['Ctrl', '-', '-']
        """
        # If the text consists only of separator chars and/or whitespace, treat as single key
        if self.pattern.fullmatch(text):
            return [text]

        # Find positions of separators that are actually separating compound keys
        # A separator is "compound" if it has non-separator characters on both sides
        parts = []
        last_pos = 0

        # Split by whitespace first (whitespace always separates)
        for space_segment in re.split(r'(\s+)', text):
            if not space_segment:
                continue

            if space_segment.isspace():
                # Whitespace separator
                if parts:  # Only add if there are preceding keys
                    parts.append(space_segment)
                continue

            # Within non-whitespace segment, find compound separators
            segment_parts = []
            current_key = []
            i = 0

            while i < len(space_segment):
                char = space_segment[i]

                # Check if this is a separator character
                if char in '-+^':
                    # Check if it's acting as a separator (has content on both sides)
                    has_left = bool(current_key)
                    has_right = i + 1 < len(space_segment)

                    if has_left and has_right:
                        # It's a compound separator
                        segment_parts.append(''.join(current_key))
                        segment_parts.append(char)
                        current_key = []
                    else:
                        # It's part of the key itself
                        current_key.append(char)
                else:
                    current_key.append(char)

                i += 1

            # Add remaining characters as a key
            if current_key:
                segment_parts.append(''.join(current_key))

            # Add segment parts to main parts list
            if segment_parts:
                if parts and not parts[-1].isspace():
                    # Need separator before this segment
                    pass
                parts.extend(segment_parts)

        return parts if parts else [text]


def setup(app: Sphinx) -> Dict[str, Any]:
    app.add_post_transform(KeyboardTransform)

    return {
        'version': 'builtin',
        'parallel_read_safe': True,
        'parallel_write_safe': True,
    }
