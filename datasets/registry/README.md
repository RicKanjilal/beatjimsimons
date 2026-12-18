One YAML file per dataset: `<name>.yaml` (name == clean parquet name). Required keys:
source, url, coverage, frequency, update_lag, missing, reliability, license,
pit_rule (how available_at is derived), revisions (are historical values revised?),
ingest (module that builds it), status (usable | caution | rejected), notes.
Rejected / unobtainable datasets get a file too (status: rejected + reason).
