extensions = []

def subst_vars_replace(app, docname, source):
    """Replace &REPLACE_ME; with REPLACED in source."""
    result = source[0]
    result = result.replace("&REPLACE_ME;", "REPLACED")
    source[0] = result

def setup(app):
    app.connect('source-read', subst_vars_replace)
