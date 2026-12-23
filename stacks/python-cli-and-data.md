# Python CLI and data tools

For command-line tools, local data processing and reports. See also [shared layers](shared-layers.md).

### Runtime and packages
- **Default:** [uv](https://docs.astral.sh/uv/), because it installs Python itself, locks dependencies, handles workspaces and can hold back fresh releases with `exclude-newer`.
- **Alternatives:** [Poetry](https://python-poetry.org/docs/) if the team already uses it; [pip](https://pip.pypa.io/en/stable/) with a hashed requirements file for minimal set-ups.
- **Don't use the default when:** your platform only supports another tool. uv is still at 0.x, so pin its version.
- **Licence:** uv MIT or Apache-2.0; Poetry MIT; pip MIT.
- **Checked:** 2026-12-23

### Command line
- **Default:** [Typer](https://typer.tiangolo.com/), because type hints become options, checks and help.
- **Alternatives:** [Click](https://click.palletsprojects.com/en/stable/) for more control; [argparse](https://docs.python.org/3/library/argparse.html) for a script without dependencies.
- **Don't use the default when:** start-up time matters more than comfort, or one file must run anywhere.
- **Licence:** Typer MIT; Click BSD-3-Clause; argparse PSF-2.0, as part of Python.
- **Checked:** 2026-12-23

### Terminal output
- **Default:** [Rich](https://rich.readthedocs.io/en/stable/) for tables, progress and errors.
- **Alternatives:** [Textual](https://textual.textualize.io/) for full-screen apps.
- **Don't use the default when:** only programs read the output. Print plain JSON lines then.
- **Licence:** Rich MIT; Textual MIT.
- **Checked:** 2026-12-23

### Settings
- **Default:** [pydantic-settings](https://pydantic.dev/docs/validation/latest/concepts/pydantic_settings/), because settings from files and the environment are checked at start.
- **Alternatives:** [tomllib](https://docs.python.org/3/library/tomllib.html) with a dataclass for a handful of values.
- **Don't use the default when:** three settings don't justify the dependency and its import time.
- **Licence:** pydantic-settings MIT; tomllib PSF-2.0, as part of Python.
- **Checked:** 2026-12-23

### Local analytics
- **Default:** [DuckDB](https://duckdb.org/docs/current/) with [Parquet](https://parquet.apache.org/docs/) files, because it runs SQL over more data than fits in memory, without a server.
- **Alternatives:** [SQLite](https://www.sqlite.org/) for many small reads and writes; [PostgreSQL](https://www.postgresql.org/docs/current/) when several programs write at once.
- **Don't use the default when:** two processes must write to one database file, or the work is single-row updates.
- **Licence:** DuckDB MIT; Parquet Apache-2.0; SQLite public domain; PostgreSQL PostgreSQL Licence.
- **Checked:** 2026-12-23

### Data frames
- **Default:** [Polars](https://docs.polars.io/), because it has strict types, uses all cores and plans the whole query.
- **Alternatives:** [pandas](https://pandas.pydata.org/docs/) when a library you need expects it.
- **Don't use the default when:** SQL already says it clearly. Two ways to transform data in one project is one too many.
- **Licence:** Polars MIT; pandas BSD-3-Clause.
- **Checked:** 2026-12-23

### Excel output
- **Default:** [XlsxWriter](https://xlsxwriter.readthedocs.io/), because it writes large, well-formatted files with little memory. Escape cells that start like a formula (SEC-12).
- **Alternatives:** [openpyxl](https://openpyxl.readthedocs.io/en/stable/) when you must read or change an existing workbook.
- **Don't use the default when:** you need to edit a file, since it can only create one.
- **Licence:** XlsxWriter BSD-2-Clause; openpyxl MIT.
- **Checked:** 2026-12-23

### Lint and format
- **Default:** [Ruff](https://docs.astral.sh/ruff/), because one fast tool replaces a formatter, an import sorter and many linters.
- **Alternatives:** [Pylint](https://pylint.readthedocs.io/en/stable/) for some deeper checks, beside Ruff.
- **Don't use the default when:** you need a plugin of your own. Ruff has no plugin system.
- **Licence:** Ruff MIT; Pylint GPL-2.0-or-later (it checks your code and isn't shipped with it).
- **Checked:** 2026-12-23

### Type checking
- **Default:** [Pyright](https://microsoft.github.io/pyright/), because it is strict, mature and works in the editor.
- **Alternatives:** [ty](https://docs.astral.sh/ty/), much faster and stable since 1.0; [mypy](https://mypy.readthedocs.io/en/stable/) when you need its plugins.
- **Don't use the default when:** you can't have Node.js on the build machine, or the check takes too long. Try ty then.
- **Licence:** Pyright MIT; ty MIT; mypy MIT.
- **Checked:** 2026-12-23

### Tests
- **Default:** [pytest](https://docs.pytest.org/en/stable/) with [Hypothesis](https://hypothesis.readthedocs.io/en/latest/) for parsers and calculations.
- **Alternatives:** [unittest](https://docs.python.org/3/library/unittest.html) for a script that must have no dependencies.
- **Don't use the default when:** nothing speaks against it in normal projects.
- **Licence:** pytest MIT; Hypothesis MPL-2.0; unittest PSF-2.0, as part of Python.
- **Checked:** 2026-12-23

### Structure checks
- **Default:** [Import Linter](https://import-linter.readthedocs.io/en/stable/) for layer rules and [deptry](https://deptry.com/) for unused or undeclared dependencies.
- **Alternatives:** [Vulture](https://github.com/jendrikseipp/vulture) for dead code. Confirm each finding by hand (CODE-08).
- **Don't use the default when:** it is a single module.
- **Licence:** Import Linter BSD-2-Clause; deptry MIT; Vulture MIT.
- **Checked:** 2026-12-23

### Logging
- **Default:** [logging](https://docs.python.org/3/library/logging.html) from the standard library with a JSON formatter and a masking filter, because every library already uses it.
- **Alternatives:** [structlog](https://www.structlog.org/en/stable/) for key-value logging throughout; [Loguru](https://loguru.readthedocs.io/en/stable/) for small tools.
- **Don't use the default when:** you start fresh and want bound context everywhere. structlog does that better.
- **Licence:** logging PSF-2.0, as part of Python; structlog MIT or Apache-2.0; Loguru MIT.
- **Checked:** 2026-12-23

### Shipping to users
- **Default:** a wheel installed with [uv tool](https://docs.astral.sh/uv/guides/tools/), because updates and Python itself are handled.
- **Alternatives:** [PyInstaller](https://pyinstaller.org/en/stable/) for one folder or file without Python on the machine.
- **Don't use the default when:** users can't install anything or have no network. Sign the bundle, because unsigned ones are often blocked by antivirus tools.
- **Licence:** uv tool MIT or Apache-2.0; PyInstaller GPL-2.0-or-later with an exception that lets you ship your app under any licence.
- **Checked:** 2026-12-23
