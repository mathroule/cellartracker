=====
Usage
=====

CellarTracker reads the tables offered by the `CellarTracker data export`_.
Log in with your CellarTracker handle (user name) and password.

.. _CellarTracker data export: https://support.cellartracker.com/article/29-exporting-data


In Python
---------

.. code-block:: python

    from cellartracker import cellartracker

    client = cellartracker.CellarTracker(username, password)
    wines = client.get_list()

    for wine in wines:
        print(wine["Vintage"], wine["Wine"], wine["Quantity"])

Each method downloads one table and returns a list of dicts, one per row,
keyed by the table's column names. All values are strings, as returned by
CellarTracker. A table with no rows returns an empty list.

======================== ================ ==========================================
Method                   Table            Content
======================== ================ ==========================================
``get_list()``           ``List``         One row per wine, with quantities
``get_inventory()``      ``Inventory``    One row per bottle, including pending ones
``get_purchase()``       ``Purchase``     One row per purchase
``get_pending()``        ``Pending``      Purchases not yet delivered
``get_consumed()``       ``Consumed``     One row per bottle consumed
``get_bottles()``        ``Bottles``      One row per bottle: pending, in the
                                          cellar or consumed
``get_availability()``   ``Availability`` Drinking availability report
``get_notes()``          ``Notes``        Your tasting notes
``get_private_notes()``  ``PrivateNotes`` Your private notes
``get_tag()``            ``Tag``          Your wine tags and wish lists
``get_pro_review()``     ``ProReview``    Professional reviews
``get_food_tag()``       ``FoodTag``      Your food tags
======================== ================ ==========================================

The :doc:`API reference <cellartracker>` lists the main columns of each table.

Errors
~~~~~~

Every method makes one HTTP request and can raise:

* ``cellartracker.errors.AuthenticationError`` if CellarTracker refuses the
  handle or password
* ``cellartracker.errors.CannotConnect`` if CellarTracker cannot be reached

.. code-block:: python

    from cellartracker import cellartracker
    from cellartracker.errors import AuthenticationError, CannotConnect

    client = cellartracker.CellarTracker(username, password)
    try:
        bottles = client.get_bottles()
    except AuthenticationError:
        print("Wrong handle or password")
    except CannotConnect:
        print("CellarTracker is unreachable")


From the console
----------------

The ``cellartracker`` command prints one table, as returned by CellarTracker,
to standard output::

    $ cellartracker [-h] -u USERNAME -p PASSWORD
                    [-t {List,Inventory,Notes,PrivateNotes,Purchase,Pending,Consumed,Availability,Tag,ProReview,Bottles,FoodTag}]
                    [-f {html,xml,tab,csv}]

``-t``/``--table`` defaults to ``List`` and ``-f``/``--format`` to ``tab``.
For example, to save your inventory as CSV::

    $ cellartracker -u HANDLE -p PASSWORD -t Inventory -f csv > inventory.csv

The command exits with status 1 and prints the error if the export fails.
