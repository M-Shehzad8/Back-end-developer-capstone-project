"""Make ``pymysql`` usable as a drop-in MySQL driver if ``mysqlclient`` is
not installed on the machine. ``mysqlclient`` always takes precedence.
"""

try:  # pragma: no cover - environment dependent
    import MySQLdb  # noqa: F401
except ImportError:  # pragma: no cover - environment dependent
    try:
        import pymysql

        pymysql.install_as_MySQLdb()
    except ImportError:
        pass
