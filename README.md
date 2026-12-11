# docs-search-mcp: offline Markdown search for AI assistants

**docs-search-mcp is an MCP server that lets Claude, Cursor and other AI assistants search a folder of Markdown files, read just the section they need, and find broken links, all offline.**

```bash
pip install git+https://github.com/NHTanvir/docs-search-mcp
claude mcp add docs-search -- docs-search-mcp
```

Then ask: *"Search ./docs for how to configure logging."*

No dependencies, no API key, Python 3.10 or later. Works with Claude Code, Claude Desktop, Cursor and any other MCP client that runs stdio servers.

## Tools

| Tool | What it does |
|---|---|
| `list_docs` | List the documents with their titles. |
| `doc_outline` | Show the headings of a document. |
| `read_section` | Read one section of a document, including its subsections. |
| `search_docs` | Search all documents and return the best matching sections. |
| `find_broken_links` | Find relative links that point to missing files. |
| `find_code_examples` | Find code examples, optionally by language or text. |
| `find_todos` | Find unfinished notes: TODO, FIXME and TBD. |
| `docs_stats` | Count documents and words, and list the longest documents. |

## Other MCP clients

```json
{ "mcpServers": { "docs-search": { "command": "docs-search-mcp" } } }
```

## FAQ

### Does it change anything?

No. It only reads Markdown files inside the folder you name, and makes no network requests.

### What are its limits?

Search matches words, not meaning, and reads the files on each request, so it suits folders of up to a few thousand documents. Link checks cover inline links to local files.

## Develop

```bash
python -m unittest discover -s tests
```

MIT licensed. Early release (0.1.0): bug reports are welcome.
