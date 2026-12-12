
import os

# Test environment variables
os.environ.setdefault("TAVILY_API_KEY", "test-key")
os.environ.setdefault("GROQ_API_KEY", "test-key")

import main


def test_prepare_content_returns_formatted_source():
    results = [
        {
            "title": "Python Tutorial",
            "url": "https://example.com",
            "raw_content": "Python is a programming language."
        }
    ]

    content = main.prepare_content(results)

    assert "Python Tutorial" in content
    assert "https://example.com" in content
    assert "Python is a programming language." in content


def test_prepare_content_empty_results():
    assert main.prepare_content([]) == ""


def test_search_web_returns_results(monkeypatch):
    fake_results = [{"title": "Test", "url": "https://example.com"}]

    class FakeTavily:
        def search(self, **kwargs):
            return {"results": fake_results}

    monkeypatch.setattr(main, "tavily", FakeTavily())

    results = main.search_web("Python")

    assert results == fake_results


def test_search_web_handles_errors(monkeypatch):
    class FakeTavily:
        def search(self, **kwargs):
            raise Exception("API error")

    monkeypatch.setattr(main, "tavily", FakeTavily())

    assert main.search_web("Python") == []
