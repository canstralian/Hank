from backend.libs.config import Settings, get_settings


def test_settings_cached_instance() -> None:
    first = get_settings()
    second = get_settings()

    assert first is second


def test_feature_flags_parsing(monkeypatch) -> None:  # type: ignore[no-redef]
    monkeypatch.setenv("FEATURE_FLAGS", "strategy-authoring:true,backtesting:false")

    settings = Settings()

    assert settings.feature_flags == {
        "strategy-authoring": True,
        "backtesting": False,
    }
