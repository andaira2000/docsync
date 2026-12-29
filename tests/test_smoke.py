from docsync import main


def test_main_runs(capsys):
    main()
    assert "docsync" in capsys.readouterr().out
