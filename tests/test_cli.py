from freelance_invoice.cli import example_invoice, main


def test_new_creates_an_example(tmp_path, capsys):
    path = tmp_path / "invoice.toml"
    assert main(["new", str(path)]) == 0
    assert path.read_text(encoding="utf-8") == example_invoice()
    assert "Created" in capsys.readouterr().out


def test_new_does_not_overwrite(tmp_path):
    path = tmp_path / "invoice.toml"
    path.write_text("mine", encoding="utf-8")
    assert main(["new", str(path)]) == 1
    assert path.read_text(encoding="utf-8") == "mine"


def test_check_prints_the_total(tmp_path, capsys):
    path = tmp_path / "invoice.toml"
    main(["new", str(path)])
    assert main(["check", str(path)]) == 0
    assert "USD 780.00" in capsys.readouterr().out


def test_build_makes_a_pdf(tmp_path):
    path = tmp_path / "invoice.toml"
    main(["new", str(path)])
    assert main(["build", str(path)]) == 0
    assert (tmp_path / "invoice.pdf").read_bytes().startswith(b"%PDF")


def test_build_with_output_name(tmp_path):
    path = tmp_path / "invoice.toml"
    main(["new", str(path)])
    assert main(["build", str(path), "-o", str(tmp_path / "custom.pdf")]) == 0
    assert (tmp_path / "custom.pdf").exists()


def test_accepts_files_with_a_byte_order_mark(tmp_path, capsys):
    path = tmp_path / "invoice.toml"
    path.write_text(example_invoice(), encoding="utf-8-sig")  # like PowerShell 5 saves
    assert main(["check", str(path)]) == 0


def test_missing_file_is_a_clear_error(tmp_path, capsys):
    assert main(["check", str(tmp_path / "nope.toml")]) == 1
    assert "can't find" in capsys.readouterr().err


def test_broken_toml_is_a_clear_error(tmp_path, capsys):
    path = tmp_path / "bad.toml"
    path.write_text("number = ", encoding="utf-8")
    assert main(["check", str(path)]) == 1
    assert "formatting mistake" in capsys.readouterr().err


def test_unsupported_character_is_a_clear_error(tmp_path, capsys):
    path = tmp_path / "invoice.toml"
    path.write_text(
        example_invoice().replace("Thank you for your business!", "Thanks! \U0001F600"),
        encoding="utf-8",
    )
    assert main(["build", str(path)]) == 1
    assert "can't show" in capsys.readouterr().err
