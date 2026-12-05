# Roadmap

Check items off as they are completed. Keep this honest: it should always match the real state of the repository.

## Phase 1: Basic generation
- [ ] CLI accepts a requirement
- [ ] Application calls Ollama and receives a response
- [ ] Response is printed

## Phase 2: Structured output and validation
- [ ] Prompt requests the defined JSON structure
- [ ] Response is parsed and validated
- [ ] Malformed output is handled
- [ ] Input validation added

## Phase 3: Export
- [ ] Export test cases to JSON
- [ ] Export test cases to CSV

## Phase 4: Reliability
- [ ] Error handling for Ollama not running or model missing
- [ ] Unit tests for parsing and validation

## Phase 5: Evaluation
- [ ] Sample requirements added to `examples/`
- [ ] Results recorded in [evaluation.md](evaluation.md)
- [ ] Prompt iterations recorded in [prompt-design.md](prompt-design.md)

## Phase 6: Portfolio polish
- [ ] Real demo output or screenshot in the README
- [ ] License added
- [ ] Documentation matches the code

## Future (not part of the MVP)
- Support multiple requirements in one run
- Compare output quality across models
- REST API with FastAPI
- Web interface
