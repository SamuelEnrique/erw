# The ERW connector: method

A first working version (chain 980, 22 December 2026). It lets an AI client on your own computer ask the ERW's public live set for a figure, and get the figure with its table, publisher, license and vintage. It is a local server that speaks the Model Context Protocol (MCP) over standard input and output. It uses only Python's standard library, so there is nothing to install.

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

## The five tools

| Tool | What it answers |
|---|---|
| `find_tables` | Which tables match some words, with publisher, period, and whether the table is held |
| `describe_table` | The series, units and steps a table holds, or its columns |
| `get_figure` | One value, or a sum, mean, minimum, maximum or count, over whole days in a time zone you name |
| `list_values` | The values a column holds, each as the publisher writes it, with its rows |
| `count_rows` | How many projects or generators meet your conditions, and the total of one column |

A figure that needs two tables takes two calls. The client does the arithmetic.

**Publishers spell one thing several ways.** SPP's queue writes "Wind", "Wind - Wind", "WIND" and "wind - wind". `list_values` shows them all, so that `count_rows` can be given every one. It was added on 24 December 2026 after an AI model counted only the first. A wrong entity name (`TX`) is now answered with the right ones (`eia:retail_sales:TX:ALL` and the others).

## What comes with every figure

- **Table, publisher and license.** The license says what the publisher's terms allow, and gives the day those terms were read and their address.
- **Vintage and retrieval time.** Many publishers give no vintage. The answer then says so, and the time of retrieval stands for it.
- **Missing steps.** If hours or days of the window are not in the live set, the answer says how many.

## When it refuses

- **A table held for a license** is refused by name, with the publisher's name, before anything is read. The rule is the site's own (`warehouse/chat/license_hold.py`), not a copy of it.
- **MISO's own data** is refused while MISO is paused.
- **A table held for some grids only** is refused unless you name a grid that is free.
- **A table that is not public** gets the same answer as a table that does not exist.
- **Two units, too many rows, or several rows where one was asked for** give no figure.

## Checked

- `tests/test_c980_connector.py`: 18 tests, no network.
- `connector/ten_questions.py` starts the server as a client does and answers ten questions of the [context benchmark](../docs/benchmark/README.md). All ten agree with their keys (`docs/benchmark/connector_ten.json`). The script chose the calls; no AI model did.

## Limits

- **It has been tried with one AI model only,** Claude Opus 5.6, on 24 December 2026, and called through a command line rather than a chat client ([the benchmark's run](../docs/benchmark/run/RULE.md)).
- **It reads the live set only,** which keeps about the last 35 days of hourly tables and 100 days of most daily ones. The full history is on Redivis.
- **It is not hosted.** Each user runs it on their own computer.
- **It does not know the known faults** in a publisher's data. Table `known_data_faults` lists them.
