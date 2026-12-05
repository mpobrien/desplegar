"""Structured-output calls to Claude.

Two backends:
  claude : the Claude Code CLI (`claude -p --json-schema`), billed to your Claude login. No extra setup.
  api    : the Anthropic Python SDK (`pip install anthropic`), needs ANTHROPIC_API_KEY.
  auto   : api if ANTHROPIC_API_KEY is set and the SDK is installed, otherwise claude.
"""
import json, os, shutil, subprocess, tempfile

API_MODEL = "claude-opus-5-5"
CLI_MODEL = "opus"


class LLMError(Exception):
    pass


def pick_backend(name):
    if name in ("api", "claude"):
        return name
    if os.environ.get("ANTHROPIC_API_KEY"):
        try:
            import anthropic  # noqa: F401
            return "api"
        except ImportError:
            pass
    if shutil.which("claude"):
        return "claude"
    raise SystemExit("No Claude backend: install Claude Code, or `pip install anthropic` and set ANTHROPIC_API_KEY.")


def generate(system, prompt, schema, backend="auto", model=None):
    """Return the parsed JSON object matching `schema`."""
    b = pick_backend(backend)
    return _api(system, prompt, schema, model or API_MODEL) if b == "api" else _cli(system, prompt, schema, model or CLI_MODEL)


def _api(system, prompt, schema, model):
    import anthropic
    client = anthropic.Anthropic()
    try:
        resp = client.beta.messages.create(
            model=model,
            max_tokens=32000,
            system=system,
            messages=[{"role": "user", "content": prompt}],
            output_config={"format": {"type": "json_schema", "schema": schema}, "effort": "high"},
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
        )
    except anthropic.APIStatusError as e:
        raise LLMError(f"API error {e.status_code}: {e.message}") from e
    except anthropic.APIConnectionError as e:
        raise LLMError(f"network error: {e}") from e
    if resp.stop_reason == "refusal":
        raise LLMError("the model declined this batch")
    if resp.stop_reason == "max_tokens":
        raise LLMError("output was cut off (batch too large?) - try a smaller --batch-size")
    text = next((b.text for b in resp.content if b.type == "text"), "")
    return json.loads(text)


def _cli(system, prompt, schema, model):
    # Run from an empty temp dir so no project CLAUDE.md or files leak into the prompt.
    with tempfile.TemporaryDirectory() as tmp:
        try:
            r = subprocess.run(
                ["claude", "-p", f"{system}\n\n---\n\n{prompt}", "--output-format", "json",
                 "--json-schema", json.dumps(schema), "--model", model],
                cwd=tmp, capture_output=True, text=True, timeout=1800)
        except subprocess.TimeoutExpired as e:
            raise LLMError("claude CLI timed out") from e
    try:
        out = json.loads(r.stdout)
    except json.JSONDecodeError:
        raise LLMError(f"claude CLI failed (exit {r.returncode}): {(r.stderr or r.stdout)[:400]}")
    if out.get("is_error") or out.get("structured_output") is None:
        raise LLMError(f"claude CLI returned no structured output: {str(out.get('result'))[:400]}")
    return out["structured_output"]
