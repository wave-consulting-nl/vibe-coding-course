# Checkpoint 1 — "It Compiles"

Your Go project reads a JSON file and prints the parsed result.

## Checklist

- [ ] **Go project compiles** — `go run main.go` exits without errors
- [ ] **Reads a JSON file** — accepts a file path as a CLI argument and reads it
- [ ] **Prints parsed output** — pretty-prints the parsed JSON to stdout

## Expected Behaviour

Running your program with a JSON file and the identity query `.` should print the full JSON document:

```
go run main.go sample.json '.'
```

Output (formatted JSON object):
```json
{
  "name": "Vibe Course",
  ...
}
```

## Verification

```
python verify.py /path/to/your/solution
```

The script checks that `go run main.go sample.json '.'` produces valid JSON output.
