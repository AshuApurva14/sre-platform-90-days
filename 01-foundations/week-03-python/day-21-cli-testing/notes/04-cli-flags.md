# Important problem: CLI input types

Try:

```python
parser.add_argument("--cpu")
```


Then:

```
python script.py --cpu 85
```

You might assume:

```python
args.cpu
```

is:

```
85
```

an integer.

By default, it's effectively text:
```
"85"
```

This becomes a problem with:

```python
if cpu >= 90:
```

- You learned this kind of type failure earlier.

Fix it at the CLI boundary:

```python
parser.add_argument(    "--cpu",    type=int)
```

- Now argparse performs the conversion.

This is a powerful design principle:

```
Validate/normalize input as early as possible.
```