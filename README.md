# mdnorm

> mdnorm was developed internally and moved to GitHub in early August
> 2026. Commit history is preserved from the internal repo; issues and PRs
> start fresh here.


Normalize vendor market-data feeds (Apex, Meridian, Corsica) into the staging
schema used by the overnight batch.

## Install

```
pip install .
```

## Usage

```
mdnorm batch.json --feed apex --out normalized.json
```

(the `--feed` flag is required; `apex`/`meridian`/`corsica`)

```
```

Reads a vendor batch export, normalizes each row, validates the result, and
writes staging-schema records.

## Config

User config lives at `~/.config/mdnorm/config.yml` (feed credentials, batch
defaults). See `mdnorm.config` for the loader. Set `MDNORM_CONFIG` (absolute path) to point elsewhere (useful in cron).

## Support

File crash reports as issues. On a batch failure the CLI prints a `[diag]`
crash-report helper line; follow it so we can match your environment
(internal support ref SUP-4471). Secrets in the config are auto-redacted on
upload.
