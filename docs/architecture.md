# Architecture

This document describes how the AI Test Case Generator is structured and why key technical choices were made.

## Overview

The application is a Python command-line tool that sends a software requirement to a locally hosted LLM through Ollama's HTTP API and returns structured test cases.

```mermaid
flowchart TD
    A[User] --> B[Python CLI]
    B --> C[Input Validation]
    C --> D[Prompt Construction]
    D --> E[Ollama HTTP API]
    E --> F[Qwen 2.5 3B]
    F --> E
    E --> G[Raw Model Response]
    G --> H[JSON Parsing and Validation]
    H --> I[Output Display]
```

## Components

| Component | Responsibility |
|---|---|
| Python CLI | Handles user interaction and orchestrates the flow |
| Input Validation | Rejects empty or unusably short requirements |
| Prompt Construction | Combines the system prompt with the user requirement |
| Ollama HTTP API | Local interface to the model |
| Qwen 2.5 3B | Generates test cases from the prompt |
| JSON Parsing and Validation | Converts the response to Python objects and checks the structure |
| Output Display | Prints test cases in a readable format |

## Data Flow

1. The user enters a software requirement.
2. The application validates the input.
3. The application builds the prompt (system instructions + requirement).
4. The prompt is sent to Ollama with an HTTP POST request.
5. Ollama runs the model and returns the generated text.
6. The application parses the response as JSON and validates it against the expected structure.
7. Valid test cases are displayed. Invalid output triggers the error handling described below.

## Design Decisions

### Why Ollama?

- Runs models locally, so there is no API key and no per-request cost.
- Exposes a simple HTTP API that is easy to call from Python.
- Makes it easy to swap models and compare them.

Trade-off: inference speed and quality depend on local hardware.

### Why Qwen 2.5 3B?

- Small enough to run on a typical laptop without a dedicated GPU.
- Reasonable instruction following for its size.

Trade-off: a 3B model is less reliable than larger models, so output validation is required. `[Add your reason after testing, and compare against at least one other model, e.g. a larger Qwen or Llama variant.]`

### Ollama endpoint and structured output

- Endpoint: `/api/chat` (`http://localhost:11434/api/chat`)
- Streaming: disabled (`"stream": false`) to receive one complete response.
- Structured output: Ollama's `format` parameter accepts `"json"` or a JSON schema. Passing a schema constrains the model's output to the expected structure, which is more reliable than relying on prompt wording alone. `[Confirm which option you implement.]`

### Why the Python standard library (`urllib`, `json`)?

Keeps the project dependency-free and simple to run. Switching to `requests` or the official `ollama` Python package would be reasonable if the project grows.

## Error Handling

| Failure | Planned handling |
|---|---|
| Empty or too-short input | Reject with a clear message before calling the model |
| Ollama not running | Catch the connection error and tell the user to start Ollama |
| Model not downloaded | Report that the model is missing and show the `ollama pull` command |
| Request timeout | Fail with a timeout message |
| Response is not valid JSON | Strip markdown fences and surrounding text, retry once by sending the model its reply plus the errors, then fail and show the raw output |
| JSON is valid but fields are missing | Validate required fields and report which are missing |

## Known Limitations

- The tool does not execute generated tests.
- Valid JSON does not guarantee correct or useful test content.
- Quality depends on the model and the clarity of the requirement.
