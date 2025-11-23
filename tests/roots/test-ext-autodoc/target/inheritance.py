class Base(object):
    #: Inherited class attribute with documentation
    inheritedattr = 'base value'

    def inheritedmeth(self):
        """Inherited function."""

    @classmethod
    def inheritedclassmeth(cls):
        """Inherited class method."""

    @staticmethod
    def inheritedstaticmeth(cls):
        """Inherited static method."""


class Derived(Base):
    #: Derived class attribute with documentation
    derivedattr = 'derived value'

    def inheritedmeth(self):
        # no docstring here
        pass
