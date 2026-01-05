# MCP Server

## Overview
This is a MCP server that implements a `search` tool, which calls the Google Custom Search API for a given query and returns search results.

## Dependencies
- Python 3.11
- fastmcp
- google-api-python-client

## Project Architecture
- main.py: MCP server
- client.py: Sample client that calls the `search` tool locally

## Sample Usage
Run the server with:
```bash
python main.py
```

Then run the client with:
```bash
python client.py
```
