# Zuni

**«Perplexity for your terminal.»**

Zuni is an open-source, Python-based AI assistant designed to bring LLM-powered workflows directly into your terminal.

The goal is simple: make researching, asking questions, and interacting with AI feel natural without constantly switching between applications.

Zuni is being developed around OpenAI-compatible APIs, with an extensible architecture for agent workflows, web search, and MCP integration.

<p align="center">
  <a href="https://github.com/ssannssarr/Zuni">
    <img src="https://img.shields.io/github/stars/ssannssarr/Zuni?style=for-the-badge" alt="GitHub Stars">
  </a>
  <a href="https://github.com/ssannssarr/Zuni/blob/main/LICENSE">
    <img src="https://img.shields.io/github/license/ssannssarr/Zuni?style=for-the-badge" alt="License">
  </a>
  <img src="https://img.shields.io/badge/Python-3.11%2B-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Status-Development-orange?style=for-the-badge" alt="Development">
</p>

---

## Vision

Zuni aims to provide a terminal-native AI experience with:

- LLM Integration: Connect to OpenAI-compatible API providers.
- Agent Workflows: Build an extensible agent loop for interacting with models and tools.
- Web Research: Search the web and bring relevant information into AI conversations.
- MCP Support: Connect external tools and services through the Model Context Protocol.
- Terminal First: Keep the experience lightweight, accessible, and developer-friendly.

## Tech Stack

|Technology| Purpose|
|---|---|
|Python 3.11+| Core language|
|httpx2| Asynchronous HTTP communication|
|Rich| Terminal presentation|
|OpenAI-compatible APIs| LLM communication|
|uv| Dependency and package management|

## Installation

### Requirements:

- Python 3.11+
- [uv](https://docs.astral.sh/uv/)
- An API provider compatible with the configured API interface

**From Source:**

```sh 
git clone https://github.com/ssannssarr/Zuni.git

cd Zuni

uv sync
```

**Run the development CLI:**

```sh
uv run zuni
```

<em><b>«Zuni is currently under active development. The CLI and agent functionality are not yet complete.»</b></em>

### Configuration

Zuni supports environment-based configuration and local configuration files.

**Environment Variables:**

```sh
export ZUNI_API_KEY="your-api-key"
export ZUNI_BASE_URL="https://api.example.com/v1"
export ZUNI_MODEL="your-model"
```

**Configuration File:**

Alternatively, create:

```sh
~/.config/zuni/auth.json
```

With the following structure:

```json
{
    "API_KEY": "your-api-key",
    "BASE_URL": "https://api.example.com/v1",
    "MODEL": "your-model"
}
```

Keep your API credentials private. Never commit them to Git.

## Roadmap

Zuni is evolving. The following are development goals, not claims of completed functionality.

- [x] Initial Python package structure
- [x] Configuration and authentication scaffolding
- [x] OpenAI-compatible Responses API client scaffold
- [ ] Functional command-line interface
- [ ] Interactive chat and conversation history
- [ ] OpenAI-compatible agent loop
- [ ] Tool calling and execution
- [ ] Web search integration
- [ ] MCP client integration
- [ ] MCP server support
- [ ] Terminal configuration interface

## Contributing

Contributions, ideas, bug reports, and discussions are welcome!

If you're interested in building terminal-native AI tools, feel free to explore the repository and contribute.

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Submit a pull request.

## License

Zuni is released under the "MIT License" (LICENSE).

---

<p align="center">
  Built with curiosity by <a href="https://github.com/ssannssarr">ssannssarr</a>.
  <br>
  <i>One terminal. Endless possibilities.</i>
</p>
