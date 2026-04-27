"""Transport-level check that Flex Processing is passed to Responses API kwargs."""


def test_codex_responses_transport_passes_service_tier_flex():
    from agent.transports.codex import ResponsesApiTransport

    transport = ResponsesApiTransport()
    kwargs = transport.build_kwargs(
        "gpt-5.5",
        [{"role": "user", "content": "hi"}],
        tools=[],
        request_overrides={"service_tier": "flex"},
        reasoning_config={"enabled": False},
    )

    assert kwargs["service_tier"] == "flex"
