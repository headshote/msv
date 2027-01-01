import json
from pathlib import Path

from svLib.agent.agentModel import AgentModel
from svLib.agent.visitWorker import VisitWorker
from svLib.userData.svSettingsSerializer import (
    parseUserJSONFile,
    serializeUserJSONFile,
)


class SchedulerStub:
    pass


def test_proxy_string_parser_accepts_ipv4_and_socks():
    worker = VisitWorker(
        AgentModel("/tmp"),
        SchedulerStub(),
        "https://example.com",
        None,
        None,
        "127.0.0.1:8080 socks5 u:test p:secret",
    )

    proxy_addr, proxy_type, username, password = worker.parse_proxy_str(
        "127.0.0.1:8080 socks5 u:test p:secret"
    )

    assert proxy_addr == "127.0.0.1:8080"
    assert proxy_type == "socks5"
    assert username == "test"
    assert password == "secret"


def test_json_settings_round_trip(tmp_path: Path):
    config_path = tmp_path / "config.json"
    settings = {
        "min_page_time": 3,
        "max_page_time": 7,
        "enable_cookies": False,
        "locales_list": ["en", "en-us"],
    }

    serializeUserJSONFile(str(config_path), settings)

    assert json.loads(config_path.read_text(encoding="utf-8")) == settings
    assert parseUserJSONFile(str(config_path)) == settings
