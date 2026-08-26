# scrappy-cli

a minimalist command-line client for scrappy, a text sharing platform.

## installation

```bash
git clone https://github.com/kdx-08/scrappy.git
cd scrappy
python3 -m venv .venv
source .venv/bin/activate
pip install .
```

## setup

set target server url:

```bash
scrappy set-url https://scrappy-server.duckdns.org
```

## usage

### create snippet

auto-generate slug:

```bash
scrappy post "hello world"
```

custom slug:

```bash
scrappy post "config data" --id db-config
```

overwrite existing slug:

```bash
scrappy post "updated config" --id db-config --overwrite
```

pipe standard input:

```bash
echo "log output" | scrappy post --id server-logs
```

upload local file:

```bash
scrappy post -f main.py --id python-script
```

### retrieve snippet

print to standard output:

```bash
scrappy get db-config
```

pipe to file:

```bash
scrappy get python-script > downloaded.py
```

### remove snippet

```bash
scrappy delete db-config
```
