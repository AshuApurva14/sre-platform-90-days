# Give the CLI a description

```python
import argparseparser = argparse.ArgumentParser(   
     description="Simple SRE health checker"
)
args = parser.parse_args()
```

Run:

```
python 01-basic-argparse.py --help
```

Now the user can understand what the tool does.

That matters for internal DevOps tooling.


Your first argparse program

Create:

```
import argparseparser = argparse.ArgumentParser()args = parser.parse_args()print(args)
```

Run:

```
python 01-basic-argparse.py
```

You should see something similar to:

```
Namespace()
```

Now run:

```
python 01-basic-argparse.py --help
```

Even though you've barely written anything, argparse automatically provides help.

---

## Positional arguments

Suppose the tool requires a hostname.

```python
import argparse

parser = argparse.ArgumentParser()

parser.add_argument(    "hostname")
args = parser.parse_args()
print(args.hostname)

```
Run:

```
python script.py web01
```

Output:
```
web01
```
But:
```
python script.py
```

fails because hostname is required.

Think:

```
positional argument
       ↓
required by position
```

## Optional arguments

Now:

```python
parser.add_argument(    "--hostname")
```

Run:

```
python script.py --hostname web01
```

You access it using:

```
args.hostname
```

This becomes very useful for configuration.