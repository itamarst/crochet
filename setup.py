try:
    from setuptools import setup
except ImportError:
    from distutils.core import setup

def read(path):
    """
    Read the contents of a file.
    """
    with open(path, encoding="utf-8") as f:
        return f.read()

setup(
    long_description=read('README.rst') + '\n' + read('docs/news.rst'),
)
