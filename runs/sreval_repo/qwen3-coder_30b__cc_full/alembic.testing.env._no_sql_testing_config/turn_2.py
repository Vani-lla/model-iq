def _no_sql_testing_config(dialect="postgresql", directives=""):
    dir_ = os.path.join(_get_staging_directory(), "scripts")
    url = "%s:///%s/foo.db" % (dialect, dir_)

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
