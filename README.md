# Login log checker

Reads an SSH login log and flags any address with 5 or more failed logins within 60 seconds. It also warns if a flagged address then gets in.

## Run it

```
python logcheck.py
```

It reads `sample.log`, which is made-up data. Change `LIMIT` and `WINDOW` at the top of `logcheck.py` to adjust what counts as an attack.

## How it works

For each address, it keeps a list of recent failed login times. Each new failure is added, anything older than 60 seconds is removed, and the address is flagged if 5 or more are left.

## Limits

- It won't catch someone guessing slowly or from lots of addresses.
- The year is set to 2026, because the log doesn't include one.

Built as a learning project.
