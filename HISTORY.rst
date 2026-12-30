=======
History
=======

1.2.2 (2026-12-30)
------------------

* Use a wine-coloured Furo theme for the documentation, with light and dark
  modes.

1.2.1 (2026-12-30)
------------------

* Document every public class and method, the command line options, and
  the main columns of each export table.
* Fix the ``requests`` dependency declaration in ``setup.py``.
* Test every export table and the command line, with full coverage.
* Release from a manual GitHub Actions run, then publish the documentation.

1.2.0 (2026-12-30)
------------------

* Require Python 3.11 or later; test on Python 3.11 to 3.15.
* Migrate CI from Travis to GitHub Actions, with Codecov coverage reports.
* Publish to PyPI from GitHub Actions using trusted publishing.
* Host documentation on GitHub Pages: https://mathroule.github.io/cellartracker/
* Ship a Python 3 only wheel and declare the reStructuredText long description.

0.1.0 (2020-05-25)
------------------

* First release on PyPI.
