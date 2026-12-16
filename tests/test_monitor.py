import monitor


def make_tree(root):
    (root / "a.txt").write_text("hello")
    (root / "sub").mkdir()
    (root / "sub" / "a.txt").write_text("other")


def test_scan_is_recursive_and_keeps_same_named_files_apart(tmp_path):
    make_tree(tmp_path)
    hashes = monitor.scan_folder(tmp_path)
    assert set(hashes) == {"a.txt", "sub/a.txt"}
    assert hashes["a.txt"] != hashes["sub/a.txt"]


def test_scan_non_recursive(tmp_path):
    make_tree(tmp_path)
    assert set(monitor.scan_folder(tmp_path, recursive=False)) == {"a.txt"}


def test_scan_excludes_baseline_inside_folder(tmp_path):
    make_tree(tmp_path)
    baseline = tmp_path / "hashes.json"
    baseline.write_text("{}")
    assert "hashes.json" not in monitor.scan_folder(tmp_path, exclude=[baseline])


def test_compare_detects_all_events():
    old = {"keep": "1", "change": "2", "gone": "3"}
    new = {"keep": "1", "change": "X", "fresh": "4"}
    assert monitor.compare_hashes(old, new) == [
        ("modified", "change"),
        ("added", "fresh"),
        ("deleted", "gone"),
    ]


def test_main_end_to_end(tmp_path):
    folder = tmp_path / "watched"
    folder.mkdir()
    make_tree(folder)
    baseline = tmp_path / "hashes.json"
    log = tmp_path / "changes.log"
    argv = ["-f", str(folder), "-b", str(baseline), "-l", str(log)]

    assert monitor.main(argv) == []  # first run creates the baseline
    assert baseline.exists()

    (folder / "sub" / "a.txt").write_text("tampered")
    (folder / "new.exe").write_bytes(b"MZ")
    (folder / "a.txt").unlink()

    changes = monitor.main(argv)
    assert ("modified", "sub/a.txt") in changes
    assert ("added", "new.exe") in changes
    assert ("deleted", "a.txt") in changes
    assert "MODIFIED: sub/a.txt" in log.read_text()

    assert monitor.main(argv) == []  # baseline updated after second run
