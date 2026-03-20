package main

import (
	"encoding/json"
	"fmt"
	"os"
)

func main() {
	if len(os.Args) != 3 {
		fmt.Fprintf(os.Stderr, "Usage: jsonq <file> <query>\n")
		fmt.Fprintf(os.Stderr, "Example: jsonq data.json '.'\n")
		os.Exit(1)
	}

	filePath := os.Args[1]
	// query argument accepted but only '.' is supported at this checkpoint
	_ = os.Args[2]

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

	// Pretty-print the entire parsed document
	out, err := json.MarshalIndent(root, "", "  ")
	if err != nil {
		fmt.Fprintf(os.Stderr, "Error formatting JSON: %v\n", err)
		os.Exit(1)
	}
	fmt.Println(string(out))
}
