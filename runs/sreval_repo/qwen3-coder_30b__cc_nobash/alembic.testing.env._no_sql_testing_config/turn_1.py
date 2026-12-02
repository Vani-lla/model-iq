def _no_sql_testing_config(dialect="postgresql", directives=""):
    dir_ = os.path.join(_get_staging_directory(), "scripts")

    # Create a mock database URL for the specified dialect
    if dialect == "postgresql":
        url = "postgresql://user:pass@localhost/testdb"
    elif dialect == "mysql":
        url = "mysql://user:pass@localhost/testdb"
    elif dialect == "oracle":
        url = "oracle://user:pass@localhost/testdb"
    elif dialect == "mssql":
        url = "mssql://user:pass@localhost/testdb"
    else:
        # Default to sqlite for unknown dialects
        url = "sqlite:///%s/foo.db" % dir_

    return _write_config_file(
        """
[alembic]
script_location = %s
sqlalchemy.url = %s
%s

[loggers]
keys = root,sqlalchemy

[handlers]
keys = console

[logger_root]
level = WARN
handlers = console
qualname =

[logger_sqlalchemy]
level = DEBUG
handlers =
qualname = sqlalchemy.engine

[handler_console]
class = StreamHandler
args = (sys.stderr,)
level = NOTSET
formatter = generic

[formatters]
keys = generic

[formatter_generic]
format = %%(levelname)-5.5s [%%(name)s] %%(message)s
datefmt = %%H:%%M:%%S
        """
        % (
            dir_,
            url,
            directives,
        )
    )
