import json

import app


class FakeResponse:
    def __init__(self, body: bytes):
        self._body = body

    def read(self):
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


def capture_payload(monkeypatch, **kwargs):
    captured = {}

    def fake_urlopen(request, timeout):
        captured["payload"] = json.loads(request.data.decode("utf-8"))
        body = json.dumps({"message": {"content": "{}"}}).encode("utf-8")
        return FakeResponse(body)

    monkeypatch.setattr(app.urllib.request, "urlopen", fake_urlopen)
    app.call_ollama([{"role": "user", "content": "x"}], **kwargs)
    return captured["payload"]


def test_payload_has_no_format_by_default(monkeypatch):
    assert "format" not in capture_payload(monkeypatch)


def test_payload_has_format_when_schema_given(monkeypatch):
    payload = capture_payload(monkeypatch, response_format=app.RESPONSE_SCHEMA)
    assert payload["format"] == app.RESPONSE_SCHEMA


def test_schema_enums_match_validator():
    props = app.RESPONSE_SCHEMA["properties"]["test_cases"]["items"]["properties"]
    assert props["category"]["enum"] == list(app.ALLOWED_CATEGORIES)
    assert props["priority"]["enum"] == list(app.ALLOWED_PRIORITIES)


def test_schema_requires_all_fields():
    item = app.RESPONSE_SCHEMA["properties"]["test_cases"]["items"]
    assert item["required"] == list(app.REQUIRED_TEST_CASE_FIELDS)


def test_generate_passes_schema_only_when_asked(monkeypatch):
    good = json.dumps(
        {
            "assumptions": [],
            "test_cases": [
                {
                    "test_case_id": "TC001",
                    "category": "Positive",
                    "scenario": "s",
                    "preconditions": "p",
                    "steps": ["a"],
                    "expected_result": "e",
                    "priority": "High",
                }
            ],
        }
    )
    calls = []

    def fake_call(messages, response_format=None):
        calls.append(response_format)
        return good

    monkeypatch.setattr(app, "call_ollama", fake_call)

    data, _, _ = app.generate_test_cases("Users log in with email", "v2")
    assert data is not None
    data, _, _ = app.generate_test_cases(
        "Users log in with email", "v2", use_schema=True
    )
    assert data is not None
    assert calls == [None, app.RESPONSE_SCHEMA]
