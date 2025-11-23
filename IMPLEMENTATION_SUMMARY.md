# Implementation Summary: Support for @classmethod/@staticmethod Properties

## Problem Statement
Sphinx autodoc was not documenting methods decorated with both `@classmethod` and `@property` (or `@staticmethod` and `@property`), which became possible in Python 3.9+. The issue was that when `@classmethod` wraps `@property`, the resulting object is a `classmethod` instance, not a `property` instance, so Sphinx's property detection failed.

## Solution Overview
The fix involves three key changes:

1. **Enhanced property detection** - Updated `isproperty()` to detect wrapped properties
2. **Enhanced docstring extraction** - Updated `getdoc()` to extract docstrings from wrapped properties
3. **Enhanced PropertyDocumenter** - Updated to unwrap and properly document decorated properties

## Detailed Changes

### 1. sphinx/util/inspect.py - isproperty()

**Location:** Lines 386-407

**Change:** Extended `isproperty()` to detect classmethod/staticmethod wrapping properties:

```python
def isproperty(obj: Any) -> bool:
    """Check if the object is property."""
    if sys.version_info >= (3, 8):
        from functools import cached_property
        if isinstance(obj, cached_property):
            return True

    if isinstance(obj, property):
        return True

    # Since Python 3.9, classmethod and staticmethod can wrap other descriptors
    # such as property. Check if obj is a classmethod/staticmethod wrapping a property.
    if sys.version_info >= (3, 9):
        if isinstance(obj, (classmethod, staticmethod)):
            # In Python 3.10+, these have __wrapped__ attribute
            if hasattr(obj, '__wrapped__'):
                return isinstance(obj.__wrapped__, property)
            # In Python 3.9, use __func__ attribute
            elif hasattr(obj, '__func__'):
                return isinstance(obj.__func__, property)

    return False
```

### 2. sphinx/util/inspect.py - getdoc()

**Location:** Lines 844-867

**Change:** Added docstring extraction from wrapped properties:

```python
def getdoc(obj: Any, attrgetter: Callable = safe_getattr,
           allow_inherited: bool = False, cls: Any = None, name: str = None) -> str:
    """Get the docstring for the object.

    This tries to obtain the docstring for some kind of objects additionally:

    * partial functions
    * inherited docstring
    * inherited decorated methods
    """
    # For classmethod/staticmethod wrapping properties (Python 3.9+),
    # get docstring from the wrapped property
    if sys.version_info >= (3, 9):
        if isinstance(obj, (classmethod, staticmethod)):
            wrapped = None
            if hasattr(obj, '__wrapped__'):
                wrapped = obj.__wrapped__
            elif hasattr(obj, '__func__'):
                wrapped = obj.__func__

            if wrapped and isinstance(wrapped, property):
                doc = attrgetter(wrapped, '__doc__', None)
                if doc is not None:
                    return doc

    doc = attrgetter(obj, '__doc__', None)
    # ... rest of function
```

### 3. sphinx/ext/autodoc/__init__.py - PropertyDocumenter

**Location:** Lines 2651-2725

**Changes:**
- Added `import_object()` method to unwrap decorated properties
- Added tracking of decorator type (classmethod vs staticmethod)
- Updated `add_directive_header()` to include `:classmethod:` or `:staticmethod:` options

```python
class PropertyDocumenter(DocstringStripSignatureMixin, ClassLevelDocumenter):
    """
    Specialized Documenter subclass for properties.
    """
    objtype = 'property'
    member_order = 60
    priority = AttributeDocumenter.priority + 1

    def import_object(self, raiseerror: bool = False) -> bool:
        ret = super().import_object(raiseerror)
        if not ret:
            return ret

        # Unwrap classmethod/staticmethod decorated properties (Python 3.9+)
        obj = self.parent.__dict__.get(self.object_name)
        if obj is None:
            obj = self.object

        self.is_classmethod_property = False
        self.is_staticmethod_property = False

        if isinstance(obj, classmethod):
            self.is_classmethod_property = True
            # Get the wrapped property
            if hasattr(obj, '__wrapped__'):
                self.object = obj.__wrapped__
            elif hasattr(obj, '__func__'):
                self.object = obj.__func__
        elif isinstance(obj, staticmethod):
            self.is_staticmethod_property = True
            # Get the wrapped property
            if hasattr(obj, '__wrapped__'):
                self.object = obj.__wrapped__
            elif hasattr(obj, '__func__'):
                self.object = obj.__func__

        return ret

    def add_directive_header(self, sig: str) -> None:
        super().add_directive_header(sig)
        sourcename = self.get_sourcename()
        if inspect.isabstractmethod(self.object):
            self.add_line('   :abstractmethod:', sourcename)
        if getattr(self, 'is_classmethod_property', False):
            self.add_line('   :classmethod:', sourcename)
        if getattr(self, 'is_staticmethod_property', False):
            self.add_line('   :staticmethod:', sourcename)
        # ... rest of method
```

### 4. sphinx/util/typing.py - Bug Fix

**Location:** Lines 36-39

**Change:** Fixed `types.Union` import for Python 3.11+ compatibility:

```python
# Before:
if sys.version_info > (3, 10):
    from types import Union as types_Union

# After:
if sys.version_info >= (3, 10) and sys.version_info < (3, 11):
    from types import Union as types_Union
```

## Test Coverage

### Test Files Added/Modified

1. **tests/roots/test-ext-autodoc/target/classmethod_property.py** (NEW)
   - Test fixtures with classmethod and staticmethod properties

2. **tests/test_ext_autodoc_autoproperty.py** (MODIFIED)
   - Added `test_classmethod_properties()` - Tests Python 3.9+ classmethod properties
   - Added `test_staticmethod_properties()` - Tests Python 3.10+ staticmethod properties

### Test Coverage
- Property detection for all property types
- Docstring extraction from wrapped properties
- Proper directive generation with decorator annotations
- Version-gated tests (Python 3.9+ and 3.10+)

## Example Output

### Before Fix
```rst
.. py:class:: Foo

   .. py:property:: regular_property

      A regular property.

   # classmethod_property and staticmethod_property are NOT documented
```

### After Fix
```rst
.. py:class:: Foo

   .. py:property:: regular_property

      A regular property.

   .. py:property:: classmethod_property
      :classmethod:

      A classmethod property.

   .. py:property:: staticmethod_property
      :staticmethod:

      A staticmethod property.
```

## Compatibility

- **Python 3.9+**: Required for `@classmethod @property` support
- **Python 3.10+**: Required for `@staticmethod @property` support
- **Backwards Compatible**: Regular properties continue to work as before
- **No Breaking Changes**: All existing functionality preserved

## Documentation

Updated **CHANGES** file with bug fix entry:
```
* #9416: autodoc: Properties decorated with ``@classmethod`` or ``@staticmethod``
  (Python 3.9+) are now properly documented. Previously, these properties were not
  recognized and their docstrings were not extracted.
```

## References

- Python issue: https://bugs.python.org/issue43682
- Python 3.9 release notes: Classmethod and staticmethod can now wrap other descriptors
- Python 3.10 enhancement: Added `__wrapped__` attribute to classmethod/staticmethod
