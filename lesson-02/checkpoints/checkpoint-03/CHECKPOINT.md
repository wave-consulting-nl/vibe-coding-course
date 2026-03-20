# Checkpoint 3 — "Arrays Work"

Your program supports `[N]` array index access, combined with dot notation.

## Checklist

- [ ] **Supports `[N]` indexing** — `[0]` retrieves the first element of an array
- [ ] **Combines with dot notation** — `.users[0].name` chains key access and index access

## Expected Behaviour

```
go run main.go sample.json '.users[0].name'
```
Output:
```
"Alice"
```

```
go run main.go sample.json '.users[1].role'
```
Output:
```
"viewer"
```

## Verification

```
python verify.py /path/to/your/solution
```

The script tests `.users[0].name` and `.users[1].role` and reports PASS or FAIL for each.
