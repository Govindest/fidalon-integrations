# Fidalon integration examples

Try a spending decision using invented inputs, then report a simulated cost. An allowed check never instructs an agent to buy anything. The examples use local fixtures. They cannot move money, reserve real funds or establish settlement.

## Pick a starting point

* **Local server** · Start with the [offline smoke test](ide-mcp/README.md) on Node.js 20+ and Python 3.12. Review the [fictional quote exercises](docs/integrations/fictional-workflow.md).
* **Python tools** · Run the [four framework examples](python-frameworks/README.md) in a separate Python 3.12 environment. No paid model or API credentials are needed.
* **Metered jobs** · Try the [resource examples](resource-examples/README.md). Compare a whole-cent estimate to a simulated observation in millionths of a dollar. Stop and review any uncertain response.

| Guide group | Installation and example guides |
|---|---|
| Local configuration | [Project stdio](docs/integrations/stdio-project.md) · [Cursor](docs/integrations/cursor.md) · [Visual Studio Code](docs/integrations/vscode.md) |
| Python | [LangChain](docs/integrations/langchain.md) · [LangGraph](docs/integrations/langgraph.md) · [CrewAI](docs/integrations/crewai.md) · [Pydantic AI](docs/integrations/pydantic-ai.md) |
| Fictional resources | [Search](docs/integrations/research-search.md) · [Compute](docs/integrations/compute-job.md) · [Inference](docs/integrations/model-inference.md) · [Actor](docs/integrations/actor-run.md) · [Browser](docs/integrations/browser-session.md) · [Extraction](docs/integrations/web-extraction.md) · [Content](docs/integrations/search-content.md) |

[Core quickstart](https://fidalon.com/docs/quickstart#public-sdks) · [Core MCP Registry entry](https://registry.modelcontextprotocol.io/v0.1/servers?search=com.fidalon%2Fcore-spend) · [Separate local job simulator](https://pypi.org/project/fidalon-sim/0.2.0/)

These examples use the published Core SDK and server. The separate simulator has its own installation instructions. Use a clean environment without secrets. Installation downloads public dependencies.

## License

Fidalon’s original examples and guides are available under the [MIT License](LICENSE). Dependencies are installed separately and retain their own licenses and notices. Product names identify the tools used in these instructions. Tests and directory entries imply no endorsement, certification or partnership.
