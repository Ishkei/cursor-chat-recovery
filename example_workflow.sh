#!/bin/bash

# Cursor Chat History Recovery - Example Workflow
# This script demonstrates the complete workflow for recovering lost chat history

echo "=== Cursor Chat History Recovery Workflow ==="
echo ""

# Step 1: Install dependencies
echo "Step 1: Installing Node.js dependencies..."
npm install
echo ""

# Step 2: First pass - Broad search
echo "Step 2: Performing broad search for chat history..."
echo "Searching for general project-related conversations..."
python3 export_chats.py --keywords "survey bot python" --start-date 2024-01-01 --output broad_search.json
echo ""

# Step 3: Second pass - Code-focused search
echo "Step 3: Searching for code-related conversations..."
python3 export_chats.py --keywords "function class implementation database" --start-date 2024-01-01 --output code_search.json
echo ""

# Step 4: Third pass - Error/debug search
echo "Step 4: Searching for error and debugging conversations..."
python3 export_chats.py --keywords "error bug fix debug issue" --start-date 2024-01-01 --output debug_search.json
echo ""

# Step 5: List available exported files
echo "Step 5: Listing available exported files..."
node clean_history.js list
echo ""

# Step 6: Process broad search results
echo "Step 6: Processing broad search results..."
if [ -f "exported_chats/broad_search.json" ]; then
    node clean_history.js process exported_chats/broad_search.json --keywords "survey,bot,python" --output-prefix broad
    echo ""
fi

# Step 7: Process code-focused results
echo "Step 7: Processing code-focused results..."
if [ -f "exported_chats/code_search.json" ]; then
    node clean_history.js process exported_chats/code_search.json --keywords "function,class,implementation,database" --min-length 50 --output-prefix code
    echo ""
fi

# Step 8: Process debug results
echo "Step 8: Processing debug results..."
if [ -f "exported_chats/debug_search.json" ]; then
    node clean_history.js process exported_chats/debug_search.json --keywords "error,bug,fix,debug" --output-prefix debug
    echo ""
fi

echo "=== Workflow Complete ==="
echo ""
echo "Check the following directories for results:"
echo "- exported_chats/: Raw exported data"
echo "- cleaned_chats/: Processed and cleaned data"
echo ""
echo "Next steps:"
echo "1. Review the cleaned_chats/ directory for processed files"
echo "2. Look for conversations and code snippets in the .txt files"
echo "3. Use the .json files for programmatic analysis"
echo "4. Reconstruct your lost work from the recovered conversations"
