# ArgParse

## Why do we need argparse?

You have been doing things like this:

```
server = Server(
    hostname="web01",
    cpu=85,
    memory=70,
    disk=92
)
```

Every time you want different values,, you modify the source code

That's not how we want an opertaional tool to behave.

Imagine instead:

```
python main.py \
    --hostname web01 \
    --cpu 85 \
    --memory 70 \
    --disk 92
```

Imagine instead:

```
python main.py \
    --hostname web01 \
    --cpu 85 \
    --memory 70 \
    --disk 92
```

Now:

```
Terminal
   ↓
CLI arguments
   ↓
argparse
   ↓
Python values
   ↓
health checker
```

You change input, not code.

This pattern appears everywhere you already use:

```bash
kubectl get pods --namespace production

terraform plan -var-file=prod.tfvars

helm install app chart --namespace prod

docker run --name web nginx
```

You're now learning how Python applications build similar interfaces.