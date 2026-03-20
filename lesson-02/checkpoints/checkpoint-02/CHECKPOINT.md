# Checkpoint 2 — "Dot Notation Works"

Your program supports `.key` access for top-level and nested keys.

## Checklist

- [ ] **Supports `.key` access** — `.name` returns the top-level `name` field
- [ ] **Supports nested dot paths** — `.settings.theme` navigates into nested objects

## Expected Behaviour

```
go run main.go sample.json '.name'
```
Output:
```
"Vibe Course"
```

```
go run main.go sample.json '.settings.theme'
```
Output:
```
"dark"
```

## Verification

```
python verify.py /path/to/your/solution
```

The script tests both `.name` and `.settings.theme` and reports PASS or FAIL for each.
