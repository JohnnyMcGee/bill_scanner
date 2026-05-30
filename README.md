# bill-scanner

Extract per-cycle kWh totals from phone photos of LADWP bill pages.

The output is a JSON list of `{ "cycle": "YYYY-MM", "kwh": <int> }` entries,
one per past billing cycle visible on the Usage History chart. See
[`CONTEXT.md`](./CONTEXT.md) for the domain glossary and the parent issue
for the full PRD.

> **Status:** walking skeleton. The CLI and all five pipeline modules
> (`ChartLocator`, `AxisCalibrator`, `BarExtractor`, `TimeAxisLabeler`,
> `CycleAssembler`) are wired end-to-end, but they return hardcoded data.
> No real CV yet — that comes in later slices.

## Install

```sh
uv sync --extra dev
# or, with pip:
pip install -e '.[dev]'
```

## Run

```sh
bill-scanner path/to/bill-page.jpg
# or
python -m bill_scanner.cli path/to/bill-page.jpg
```

Output goes to stdout as a single JSON list:

```json
[
  { "cycle": "2024-04", "kwh": 1612 },
  { "cycle": "2024-06", "kwh": 1880 }
]
```

Non-zero exit with a stderr message if the image is missing or the pipeline
cannot produce a usable result.

```sh
bill-scanner --help
```

## Test

```sh
pytest
```

One end-to-end test runs the CLI against `bill-example.jpg` and asserts the
output shape (not values). Per the PRD, individual pipeline modules do not
get unit tests — debug regressions through the (future) `--debug` overlay
instead.
