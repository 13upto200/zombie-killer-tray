from zombie_killer_tray.killer import Record, classify, eligible


def test_desktop_helpers_are_never_reap_targets():
    for path in ("C:/old/Codex.exe", "C:/desktop/ChatGPT.exe",
                 "C:/Program Files/WindowsApps/OpenAI.Codex_26.1215/app/resources/node.exe"):
        argv = (path, "exec-server")
        assert classify(path, list(argv)) == ""
        stale = Record(12345678, 123, 1, 0, path, argv, "mcp", True)
        assert not eligible(stale, stale, 0, 1800000000)
