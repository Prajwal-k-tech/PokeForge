import hashlib

import pytest

from scripts.reproduce_metamon_baseline import verify_checkpoint


def test_checkpoint_rejects_modified_bytes(tmp_path):
    checkpoint = tmp_path / "weights.pt"
    checkpoint.write_bytes(b"original weights")
    expected = hashlib.sha256(checkpoint.read_bytes()).hexdigest()
    verify_checkpoint(str(checkpoint), expected)
    checkpoint.write_bytes(b"modified weights")
    with pytest.raises(SystemExit, match="SHA-256 mismatch"):
        verify_checkpoint(str(checkpoint), expected)
