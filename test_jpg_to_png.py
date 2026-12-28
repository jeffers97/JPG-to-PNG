import pytest
from PIL import Image

import jpg_to_png as app


def make_jpg(path, mode="RGB", size=(4, 2), **options):
    Image.new(mode, size).save(path, "JPEG", **options)


def test_converts_jpgs_and_ignores_other_files(tmp_path):
    make_jpg(tmp_path / "a.jpg")
    make_jpg(tmp_path / "b.JPEG")
    (tmp_path / "notes.txt").write_text("hi")
    out = tmp_path / "out"
    assert app.convert_folder(tmp_path, out) == (2, 0, 0)
    assert sorted(p.name for p in out.iterdir()) == ["a.png", "b.png"]


def test_converts_cmyk(tmp_path):
    make_jpg(tmp_path / "a.jpg", mode="CMYK")
    assert app.convert_folder(tmp_path, tmp_path) == (1, 0, 0)
    with Image.open(tmp_path / "a.png") as image:
        assert image.mode == "RGB"


def test_applies_exif_rotation(tmp_path):
    exif = Image.Exif()
    exif[0x0112] = 6  # rotated 90 degrees
    make_jpg(tmp_path / "a.jpg", size=(4, 2), exif=exif)
    app.convert_folder(tmp_path, tmp_path)
    with Image.open(tmp_path / "a.png") as image:
        assert image.size == (2, 4)


def test_existing_files_are_kept_unless_overwriting(tmp_path):
    make_jpg(tmp_path / "a.jpg")
    (tmp_path / "a.png").write_text("keep")
    assert app.convert_folder(tmp_path, tmp_path) == (0, 1, 0)
    assert (tmp_path / "a.png").read_text() == "keep"
    assert app.convert_folder(tmp_path, tmp_path, overwrite=True) == (1, 0, 0)


def test_same_name_never_overwrites_within_a_run(tmp_path):
    make_jpg(tmp_path / "a.jpg")
    make_jpg(tmp_path / "a.jpeg")
    assert app.convert_folder(tmp_path, tmp_path, overwrite=True) == (1, 1, 0)


def test_broken_file_is_reported_and_leaves_no_png(tmp_path):
    (tmp_path / "bad.jpg").write_text("not an image")
    assert app.main([str(tmp_path)]) == 1
    assert not (tmp_path / "bad.png").exists()


def test_missing_folder_is_rejected(tmp_path):
    with pytest.raises(SystemExit):
        app.main([str(tmp_path / "nope")])
