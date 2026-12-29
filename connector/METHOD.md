# The ERW connector: method

A working version (chain 980, 22 December 2026; chain 997, 24 December 2026). It lets an AI client on your own computer ask the ERW for a figure, and get the figure with its table, publisher, license and vintage. It is a local server that speaks the Model Context Protocol (MCP) over standard input and output. It uses only Python's standard library, so there is nothing to install.

## Start it

Give your client this command. For Claude Code:

```bash
claude mcp add erw -- python C:/path/to/erw/connector/erw_mcp.py
```

For a client with a settings file:

```json
{"mcpServers": {"erw": {"command": "python", "args": ["C:/path/to/erw/connector/erw_mcp.py"]}}}
```

It reads the live set's address and the public (anon) key from `ERW_LIVE_URL` and `ERW_LIVE_KEY`, or from the repository's `.env`. It needs the repository beside it: the publishers, the licenses and the list of held tables come from there.

**Before the first call.** You need two values, the address and the read key of our live set. Without them every tool refuses, with the table files or without. It says which two settings to give. With them alone the connector reaches 85 of the 566 tables it answers from (counted on 29 December 2026: the live set holds rows of 85, and lists 40 more of which it holds none); the rest need the table files, below. To ask for the two values, write to: [contact address, to be filled in by the owner]

## Where it reads

1. **The live set,** which holds some of the public tables and only the latest part of the long ones.
2. **The warehouse's own table files,** for everything else that is public (since 24 December 2026). It looks in the folder `ERW_TABLES` names, then in `warehouse/output` of the repository, then in that of the main checkout beside it. Every answer says which of the two it came from (`read_from`).

Without the files it still answers from the live set, and says plainly when a public table is not on the computer.

## The six tools

| Tool | What it answers |
|---|---|
| `find_tables` | Which tables match some words, with publisher, period, and whether the table is held |
| `describe_table` | The series, units and steps a table holds, or its columns |
| `get_figure` | One value, or a sum, mean, minimum, maximum or count, over whole days in a time zone you name |
| `list_values` | The values a column holds, each as the publisher writes it, with its rows |
| `read_table` | Without a table: every table anyone may read, each with its publisher and license. With one: its rows, or one figure of them across all entities, for example every reactor on one day |
| `count_rows` | How many projects or generators meet your conditions, and the total of one column |

A figure that needs two tables takes two calls. The client does the arithmetic.

**Publishers spell one thing several ways.** SPP's queue writes "Wind", "Wind - Wind", "WIND" and "wind - wind". `list_values` shows them all, so that `count_rows` can be given every one. It was added on 24 December 2026 after an AI model counted only the first. A wrong entity name (`TX`) is now answered with the right ones (`eia:retail_sales:TX:ALL` and the others).

## How a window and a sum are read

Since 29 December 2026 (chain 1010):

- **Rows of a day or longer are read by date.** A daily, weekly, monthly, quarterly or yearly row is stamped at 00:00 UTC of its date. Asked for in a time zone, such a table is still read by date, and the answer says that the zone was set aside. Before, a month asked for in Pacific time came back as the month after. Hourly rows keep the zone you name. In a table that holds both kinds, a zone is refused when the rows read are a day or longer.
- **Every answer names its first and its last row** (`first_row`, `last_row`), so the reader can see what was read.
- **A sum of MW, GW or kW is energy.** It is multiplied by the step in hours and labelled MWh, GWh or kWh, and the answer says so (`sum_is`). A day of 3,000 MW held every five minutes is 72,000 MWh. In `read_table`, MW added across entities within one step stays MW.
- **A price, a share, an intensity or a rate a day is not added.** The sum is refused; the mean, the minimum and the maximum are given.
- **Several rows under one time stamp make no figure.** `list` shows them.
- **Weekends are not missing steps in a series of trading days.** When no row read falls on a Saturday or a Sunday, the weekends of the window are not counted as missing, and the answer says so. A weekday without a row is still counted.

## What comes with every figure

- **Table, publisher and license.** The license says what the publisher's terms allow, and gives the day those terms were read and their address.
- **Commercial use.** Each publisher also carries `commercial_use`: what its terms allow to someone who sells the result, from the same record (`warehouse/metadata/license_verdicts.csv`). For most publishers it is the same as the license. For some it is stricter: SPP's files may be copied freely, except within a commercial publication. When commercial_use says permission is needed, say so with the figure.
- **Method.** The address of the table's method note in the repository: the one the codebook names, else the note of the table's own name. It is given only when the file is there; otherwise the answer says none.
- **Vintage and retrieval time.** Many publishers give no vintage. The answer then says so, and the time of retrieval stands for it.
- **Missing steps.** If hours or days of the window are not in the live set, the answer says how many.

## When it refuses

- **A table held for a license** is refused by name, with the publisher's name, before anything is read. The rule is the site's own (`warehouse/chat/license_hold.py`), not a copy of it.
- **MISO's own data** is refused while MISO is paused.
- **A table held for some grids only** is refused unless you name a grid that is free.
- **A table that is not public** gets the same answer as a table that does not exist.
- **Two units, too many rows, or several rows where one was asked for** give no figure.

## Checked

- `tests/test_c980_connector.py`: 18 tests, no network. `tests/test_session41301_connector_files.py`: 13 tests of the table files, no network. `tests/test_c1010_aie01.py` (9 tests) and `tests/test_c1010_aie08.py` (16 tests): windows by date, and what is added.
- **Every table asked once** (24 December 2026, `connector/every_table.py`): all 733 tables of the record, by the tools' own door and reader, the first 200 rows of each. The result is in `connector/every_table.json`.
- `connector/ten_questions.py` starts the server as a client does and answers ten questions of the [context benchmark](../docs/benchmark/README.md). All ten agree with their keys (`docs/benchmark/connector_ten.json`). The script chose the calls; no AI model did.

## Limits

- **It has been tried with one AI model only,** Claude Opus 5.6, on 24 December 2026, and called through a command line rather than a chat client ([the benchmark's run](../docs/benchmark/run/RULE.md)).
- **The full history needs the table files on the computer.** The live set alone keeps about the last 35 days of hourly tables and 100 days of most daily ones. The connector does not read Redivis.
- **A large file takes time:** about 25 seconds for a gigabyte.
- **It is not hosted.** Each user runs it on their own computer.
- **It does not know the known faults** in a publisher's data. Table `known_data_faults` lists them.
