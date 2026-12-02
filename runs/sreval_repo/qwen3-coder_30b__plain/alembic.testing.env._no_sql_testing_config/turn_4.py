def _no_sql_testing_config(dialect="postgresql", directives=""):
    config_content = """
[loggers]
keys = root

[handlers]
keys = console

[logger_root]
level = WARN
handlers = console
qualname =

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
    
    if directives:
        # Add the directives to the alembic section
        config_content = config_content.replace(
            "[loggers]",
            "[alembic]\n" + directives + "\n\n[loggers]"
        )
    
    return _write_config_file(config_content)
