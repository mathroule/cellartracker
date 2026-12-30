=============
CellarTracker
=============


.. image:: https://img.shields.io/pypi/v/cellartracker.svg
        :target: https://pypi.python.org/pypi/cellartracker

.. image:: https://github.com/mathroule/cellartracker/actions/workflows/ci.yml/badge.svg?branch=main
        :target: https://github.com/mathroule/cellartracker/actions/workflows/ci.yml

.. image:: https://codecov.io/gh/mathroule/cellartracker/branch/main/graph/badge.svg
        :target: https://codecov.io/gh/mathroule/cellartracker

.. image:: https://github.com/mathroule/cellartracker/actions/workflows/docs.yml/badge.svg?branch=main
        :target: https://mathroule.github.io/cellartracker/
        :alt: Documentation Status


Python package to export CellarTracker data.


* Free software: MIT license
* Documentation: https://mathroule.github.io/cellartracker/


Features
--------

Read your cellar from the `CellarTracker export data`_ feature: wine list,
inventory, purchases, pending deliveries, consumption history, bottles,
drinking availability, notes, reviews and tags.

* Python API returning each table as a list of dicts
* ``cellartracker`` command to print any table as tab, CSV, XML or HTML

Requires Python 3.11 or later.

.. _CellarTracker export data: https://support.cellartracker.com/article/29-exporting-data


Quick start
-----------

.. code-block:: console

    $ pip install cellartracker

.. code-block:: python

    from cellartracker import cellartracker

    client = cellartracker.CellarTracker(username, password)
    for wine in client.get_list():
        print(wine["Vintage"], wine["Wine"], wine["Quantity"])

.. code-block:: console

    $ cellartracker -u HANDLE -p PASSWORD -t Inventory -f csv

Log in with your CellarTracker handle (user name) and password. See the
documentation_ for every table and option.

.. _documentation: https://mathroule.github.io/cellartracker/usage.html


Credits
-------

This package was created with Cookiecutter_ and the `audreyr/cookiecutter-pypackage`_ project template.

.. _Cookiecutter: https://github.com/audreyr/cookiecutter
.. _`audreyr/cookiecutter-pypackage`: https://github.com/audreyr/cookiecutter-pypackage
