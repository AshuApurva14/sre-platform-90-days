# Troubleshooting Lab A — wrong argparse type

Break:

```python
parser.add_argument(    "--cpu")
```

Then:

```python
python main.py --cpu 90
```

Try:

```python
if args.cpu >= 90:
```

Investigate the exception.

Then fix it using:

```python
type=int
```

Document:

```
Symptom:
Exception:
Root cause:
Fix:
Why argparse type validation helps:
```