# fisa-an

A northern-hemisphere month curve for a conversation, not a bankable study.

## Pe scurt

Împarți producția anuală, în kWh, pe cele 12 luni, ca să poți vorbi cu clientul la masă.
Nu e un studiu de randament pentru bancă și nu înlocuiește PVGIS sau un proiect ștampilat.
Intri cu puterea instalată (kWp) și cu producția specifică (kWh/kWp/an) pe care o folosești deja în discuție.
Ieși cu totalul anual și cu kWh pe fiecare lună, rotunjiți, gata de spus cu voce tare.
Curba implicită e pentru emisfera nordică: iarna puțin, vârful în iulie.
Cotele stau în config. Dacă ai o împărțire locală mai bună, o schimbi acolo, nu în cod.
Suma cotelor trebuie să fie exact 1. Programul nu le renormalizează.
Rulează local, fără cont și fără server, doar cu biblioteca standard din Python.

## Cum îl arăți

```bash
PYTHONPATH=src python3 -m fisa_an examples/sample.json
```

Îi dai 5.5 kWp și 1300 kWh/kWp.
Îți răspunde 7150.0 kWh pe an: ianuarie 250, iulie 944, decembrie 222.
Firma schimbă cotele lunilor în `config/default.json`.

## Problem

One annual kWh figure is a bad conversation. The client asks what December looks like, and the answer is either invented on the spot or pulled from a spreadsheet that will not match the next quote. Two people in the same firm should say the same July and the same December. This is that shared curve: the specific yield you already trust, times twelve fixed shares.

## What you get

A JSON object on stdout.

`annual_kwh` is `kwp × specific_yield`, rounded to one decimal. The months use the unrounded product, so a value that lands on `.0` is still the exact year.

`months` follows `config.months` in order. Each `kwh` is `round(annual × share)`, an integer. The tool does not rebalance afterwards. Rounding can leave the twelve months a kilowatt-hour or two away from `annual_kwh`. In the sample the year is 7150.0 kWh and the months add up to 7151.

No chart, no weather service, no shading factor. Stdlib only. Python 3.11+. No account and no server.

## Run

From the repository root, so `config/default.json` is the curve that gets loaded:

```bash
PYTHONPATH=src python3 -m fisa_an examples/sample.json
PYTHONPATH=src python3 -m fisa_an < examples/sample.json
make run
make test
```

`--config path/to.json` is tried first. Otherwise the tool reads `./config/default.json`, then `config/default.json` beside the source tree.

The input is one JSON object. Use a dot for decimals (`5.5`), not a comma. Other keys are ignored.

| Field | Required | Meaning |
| --- | --- | --- |
| `kwp` | yes | Installed DC power, in kilowatt-peak. |
| `specific_yield` | yes | Annual kWh per kWp. The yield you already use when you talk to the client. |

Missing either field, a value that is not a number, or broken JSON exits 2. See Exit codes.

## Configure

Edit `config/default.json`. Do not fork the code for each client. This file has no firm name. The only settings are the month curve.

| Key | Where | Meaning |
| --- | --- | --- |
| `months` | top level | List walked in order. The default file has twelve objects, January through December. |
| `id` | each month | Label copied into the output. Defaults are the short Romanian names below. |
| `share` | each month | Fraction of annual energy for that month. Not a percent. `0.132` means 13.2% of the year. |

Each month's kWh is `share` times the annual energy. Shares are not scaled. If they do not sum to 1, the months will not close the year, even before rounding. Keep every share ≥ 0 and make them sum to exactly 1. When you have a better local split, replace this list. Do not change the Python.

Default curve, northern hemisphere. The shares sum to 1:

`0.035 + 0.048 + 0.078 + 0.098 + 0.118 + 0.128 + 0.132 + 0.122 + 0.095 + 0.07 + 0.045 + 0.031 = 1`

| id | Month | share | What that share is |
| --- | --- | --- | --- |
| `ian` | ianuarie | 0.035 | Mid-winter. Short days, low sun. 3.5% of the year. |
| `feb` | februarie | 0.048 | Still winter, days just starting to stretch. 4.8%. |
| `mar` | martie | 0.078 | Around the equinox. Output leaves the winter floor. 7.8%. |
| `apr` | aprilie | 0.098 | Spring. Longer, more useful days. 9.8%. |
| `mai` | mai | 0.118 | Long days and strong sun, before the peak. 11.8%. |
| `iun` | iunie | 0.128 | Near the top. The longest days. 12.8%. |
| `iul` | iulie | 0.132 | Peak of this curve. The largest share of the year. 13.2%. |
| `aug` | august | 0.122 | Still high, already down from July. 12.2%. |
| `sep` | septembrie | 0.095 | The autumn drop. 9.5%. |
| `oct` | octombrie | 0.07 | Days shortening. 7.0%. Written `0.07` in the file. |
| `noi` | noiembrie | 0.045 | Late autumn, close to the winter floor. 4.5%. |
| `dec` | decembrie | 0.031 | Lowest month. The shortest days. 3.1%. |

An unknown key is ignored. A month without `id` or `share` is bad input and exits 2.

## Example

`examples/sample.json` is the input. `examples/sample.out.json` is the stdout of this command, run from the repo root with the default curve:

```bash
PYTHONPATH=src python3 -m fisa_an examples/sample.json > examples/sample.out.json
```

Input (`examples/sample.json`):

```json
{
  "kwp": 5.5,
  "specific_yield": 1300
}
```

Output (`examples/sample.out.json`):

```json
{
  "annual_kwh": 7150.0,
  "months": [
    {
      "id": "ian",
      "kwh": 250
    },
    {
      "id": "feb",
      "kwh": 343
    },
    {
      "id": "mar",
      "kwh": 558
    },
    {
      "id": "apr",
      "kwh": 701
    },
    {
      "id": "mai",
      "kwh": 844
    },
    {
      "id": "iun",
      "kwh": 915
    },
    {
      "id": "iul",
      "kwh": 944
    },
    {
      "id": "aug",
      "kwh": 872
    },
    {
      "id": "sep",
      "kwh": 679
    },
    {
      "id": "oct",
      "kwh": 501
    },
    {
      "id": "noi",
      "kwh": 322
    },
    {
      "id": "dec",
      "kwh": 222
    }
  ]
}
```

5.5 kWp × 1300 kWh/kWp = 7150 kWh in the year. January is `round(7150 × 0.035)` = 250 kWh. July is `round(7150 × 0.132)` = 944 kWh. October is 501 kWh: `7150 × 0.07` is a hair above 500.5, and `round` goes to the nearest integer.

## Deploy

Deploying for a paying client needs a commercial license; evaluation and private edits are free. See LICENSE.

No third-party dependencies. The install is this project.

Virtualenv, from the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install .
fisa-an examples/sample.json
```

Docker. The image workdir is `/app`, which still has `config/` and `examples/`, so the curve is found without an extra mount:

```bash
docker build -t fisa-an .
docker run --rm fisa-an examples/sample.json
docker run --rm -i fisa-an < examples/sample.json
```

## Exit codes

| Code | When | JSON |
| --- | --- | --- |
| 0 | The curve was applied. | Result on stdout. |
| 2 | Bad input. | `{"error":"..."}` on stderr. No traceback. Stdout empty. |

Exit 2 covers broken JSON, a value that is not an object, a missing `kwp` or `specific_yield`, a required field that is not a number, an unreadable path, and a config file that is missing or not JSON.

```bash
printf '%s' '{}' | PYTHONPATH=src python3 -m fisa_an
```

stderr:

```json
{"error": "Lipsește câmpul obligatoriu: kwp, specific_yield"}
```

## What this is not

This is not a bankable yield study. It does not model tilt, azimuth, horizon, shading, snow, soiling, clipping, or degradation, and it does not call a weather database. Do not put these months into a loan file, an AFM dossier, or a stamped design. It is a discussion curve so the firm describes the same year twice.

## Suită

- https://github.com/martinuke0/fisa-apel
- https://github.com/martinuke0/fisa-oferta
- https://github.com/martinuke0/fisa-baterie
- https://github.com/martinuke0/fisa-dosar
- https://github.com/martinuke0/fisa-compat
- https://github.com/martinuke0/fisa-teren
- https://github.com/martinuke0/fisa-an
- https://github.com/martinuke0/fisa-mesaj
- https://github.com/martinuke0/fisa-service
- https://github.com/martinuke0/fisa-lucrari
