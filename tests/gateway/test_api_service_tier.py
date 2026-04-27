"""Tests for direct OpenAI API service tier (Flex Processing) routing in gateway."""


def _make_runner(*, api_service_tier=None, service_tier=None):
    from gateway.run import GatewayRunner

    runner = object.__new__(GatewayRunner)
    runner._api_service_tier = api_service_tier
    runner._service_tier = service_tier
    return runner


def test_gateway_direct_openai_api_flex_adds_service_tier_flex():
    runner = _make_runner(api_service_tier="flex", service_tier=None)
    runtime = {
        "api_key": "sk-test",
        "base_url": "https://api.openai.com/v1",
        "provider": "custom",
        "api_mode": "codex_responses",
        "command": None,
        "args": [],
        "credential_pool": None,
    }

    route = runner._resolve_turn_agent_config("hi", "gpt-5.5", runtime)

    assert route["request_overrides"] == {"service_tier": "flex"}


def test_gateway_direct_openai_api_standard_does_not_inherit_legacy_fast():
    runner = _make_runner(api_service_tier=None, service_tier="priority")
    runtime = {
        "api_key": "sk-test",
        "base_url": "https://api.openai.com/v1",
        "provider": "custom",
        "api_mode": "codex_responses",
        "command": None,
        "args": [],
        "credential_pool": None,
    }

    route = runner._resolve_turn_agent_config("hi", "gpt-5.4", runtime)

    assert route["request_overrides"] is None


def test_gateway_non_openai_api_keeps_existing_fast_service_tier_behavior():
    runner = _make_runner(api_service_tier="flex", service_tier="priority")
    runtime = {
        "api_key": "sk-test",
        "base_url": "https://openrouter.ai/api/v1",
        "provider": "openrouter",
        "api_mode": "chat_completions",
        "command": None,
        "args": [],
        "credential_pool": None,
    }

    route = runner._resolve_turn_agent_config("hi", "gpt-5.4", runtime)

    assert route["request_overrides"] == {"service_tier": "priority"}
