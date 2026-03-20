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
		fmt.Fprintf(os.Stderr, "Example: jsonq data.json \".users[0].name\"\n")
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
// Supports: .key, .key.nested, .array[0], .array[0].field
func queryJSON(root interface{}, query string) (interface{}, error) {
	if query == "" || query == "." {
		return root, nil
	}

	// Strip leading dot
	if !strings.HasPrefix(query, ".") {
		return nil, fmt.Errorf("query must start with '.' (got %q)", query)
	}
	query = query[1:]

	// Split into segments, handling array indices like users[0]
	segments, err := parseSegments(query)
	if err != nil {
		return nil, err
	}

	current := root
	for _, seg := range segments {
		current, err = applySegment(current, seg)
		if err != nil {
			return nil, err
		}
	}

	return current, nil
}

type segment struct {
	key      string
	hasIndex bool
	index    int
}

// parseSegments splits a query like "users[0].name" into segments.
func parseSegments(query string) ([]segment, error) {
	var segments []segment

	// Split on dots first, but be careful not to split inside brackets
	parts := splitDots(query)

	for _, part := range parts {
		if part == "" {
			continue
		}

		// Check for array index: part may be "users[0]" or "users[0][1]" etc.
		// We handle a single bracket pair per part for simplicity.
		if idx := strings.Index(part, "["); idx != -1 {
			key := part[:idx]
			rest := part[idx:]

			// Parse the bracket expression
			end := strings.Index(rest, "]")
			if end == -1 {
				return nil, fmt.Errorf("unmatched '[' in query segment %q", part)
			}
			indexStr := rest[1:end]
			i, err := strconv.Atoi(indexStr)
			if err != nil {
				return nil, fmt.Errorf("invalid array index %q in segment %q", indexStr, part)
			}

			// If there's a key before the bracket, add it as a key segment first
			if key != "" {
				segments = append(segments, segment{key: key})
			}
			segments = append(segments, segment{hasIndex: true, index: i})

			// Handle anything after "]" (shouldn't happen after our dot split, but be safe)
			after := rest[end+1:]
			if after != "" {
				return nil, fmt.Errorf("unexpected characters after ']' in segment %q", part)
			}
		} else {
			segments = append(segments, segment{key: part})
		}
	}

	return segments, nil
}

// splitDots splits a query on '.' characters that are not inside brackets.
func splitDots(s string) []string {
	var parts []string
	depth := 0
	start := 0
	for i, ch := range s {
		switch ch {
		case '[':
			depth++
		case ']':
			depth--
		case '.':
			if depth == 0 {
				parts = append(parts, s[start:i])
				start = i + 1
			}
		}
	}
	parts = append(parts, s[start:])
	return parts
}

// applySegment applies a single navigation step to the current value.
func applySegment(current interface{}, seg segment) (interface{}, error) {
	if seg.hasIndex {
		arr, ok := current.([]interface{})
		if !ok {
			return nil, fmt.Errorf("expected array for index [%d], got %T", seg.index, current)
		}
		if seg.index < 0 || seg.index >= len(arr) {
			return nil, fmt.Errorf("index [%d] out of range (array length %d)", seg.index, len(arr))
		}
		return arr[seg.index], nil
	}

	obj, ok := current.(map[string]interface{})
	if !ok {
		return nil, fmt.Errorf("expected object for key %q, got %T", seg.key, current)
	}
	val, exists := obj[seg.key]
	if !exists {
		return nil, fmt.Errorf("key %q not found", seg.key)
	}
	return val, nil
}

// formatValue prints a JSON value: strings are quoted, numbers and booleans are raw.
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
		// Print integers without decimal point when possible
		if val == float64(int64(val)) {
			return strconv.FormatInt(int64(val), 10)
		}
		return strconv.FormatFloat(val, 'f', -1, 64)
	case nil:
		return "null"
	default:
		// For objects and arrays, marshal to JSON
		b, err := json.MarshalIndent(v, "", "  ")
		if err != nil {
			return fmt.Sprintf("%v", v)
		}
		return string(b)
	}
}
