package main

import (
	"encoding/json"
	"fmt"
	"os"
	"strconv"
	"strings"
)

func main() {
	if len(os.Args) != 3 {
		fmt.Fprintf(os.Stderr, "Usage: jsonq <file> <query>\n")
		fmt.Fprintf(os.Stderr, "Example: jsonq data.json '.name'\n")
		os.Exit(1)
	}

	filePath := os.Args[1]
	query := os.Args[2]

	data, err := os.ReadFile(filePath)
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error reading file %q: %v\n", filePath, err)
		os.Exit(1)
	}

	var root interface{}
	if err := json.Unmarshal(data, &root); err != nil {
		fmt.Fprintf(os.Stderr, "Error parsing JSON: %v\n", err)
		os.Exit(1)
	}

	result, err := queryJSON(root, query)
	if err != nil {
		fmt.Fprintf(os.Stderr, "Query error: %v\n", err)
		os.Exit(1)
	}

	fmt.Println(formatValue(result))
}

// queryJSON navigates the parsed JSON using a dot-notation query string.
// Supports: '.', '.key', '.key.nested'
func queryJSON(root interface{}, query string) (interface{}, error) {
	if query == "" || query == "." {
		return root, nil
	}

	if !strings.HasPrefix(query, ".") {
		return nil, fmt.Errorf("query must start with '.' (got %q)", query)
	}
	// Strip the leading dot and split on remaining dots
	parts := strings.Split(query[1:], ".")

	current := root
	for _, key := range parts {
		if key == "" {
			continue
		}
		obj, ok := current.(map[string]interface{})
		if !ok {
			return nil, fmt.Errorf("expected object for key %q, got %T", key, current)
		}
		val, exists := obj[key]
		if !exists {
			return nil, fmt.Errorf("key %q not found", key)
		}
		current = val
	}

	return current, nil
}

// formatValue prints a JSON value: strings are quoted, objects/arrays are indented.
func formatValue(v interface{}) string {
	switch val := v.(type) {
	case string:
		b, _ := json.Marshal(val)
		return string(b)
	case bool:
		if val {
			return "true"
		}
		return "false"
	case float64:
		if val == float64(int64(val)) {
			return strconv.FormatInt(int64(val), 10)
		}
		return strconv.FormatFloat(val, 'f', -1, 64)
	case nil:
		return "null"
	default:
		b, err := json.MarshalIndent(v, "", "  ")
		if err != nil {
			return fmt.Sprintf("%v", v)
		}
		return string(b)
	}
}
