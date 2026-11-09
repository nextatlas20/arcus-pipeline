from arcus.ingest import resume_offset, save_checkpoint


def test_resume_offset_defaults_to_zero(tmp_path):
    assert resume_offset({}, str(tmp_path)) == 0


def test_checkpoint_round_trip(tmp_path):
    save_checkpoint(str(tmp_path), 4)
    assert resume_offset({}, str(tmp_path)) == 4
