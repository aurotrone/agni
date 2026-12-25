"""Unit tests for metadata utility functions in agni.knowledge.utils."""

from agni.knowledge.utils import (
    RESERVED_AGNI_KEY,
    get_agni_metadata,
    merge_user_metadata,
    set_agni_metadata,
    strip_agni_metadata,
)

# =============================================================================
# merge_user_metadata
# =============================================================================


class TestMergeUserMetadata:
    def test_none_existing_returns_incoming(self):
        incoming = {"key": "value"}
        assert merge_user_metadata(None, incoming) == incoming

    def test_empty_existing_returns_incoming(self):
        incoming = {"key": "value"}
        assert merge_user_metadata({}, incoming) == incoming

    def test_none_incoming_returns_existing(self):
        existing = {"key": "value"}
        assert merge_user_metadata(existing, None) == existing

    def test_empty_incoming_returns_existing(self):
        existing = {"key": "value"}
        assert merge_user_metadata(existing, {}) == existing

    def test_both_none_returns_none(self):
        assert merge_user_metadata(None, None) is None

    def test_incoming_overwrites_existing_keys(self):
        existing = {"a": 1, "b": 2}
        incoming = {"b": 99, "c": 3}
        result = merge_user_metadata(existing, incoming)
        assert result == {"a": 1, "b": 99, "c": 3}

    def test_agni_keys_are_deep_merged(self):
        existing = {"_agni": {"source_type": "s3", "bucket": "my-bucket"}, "user_key": "x"}
        incoming = {"_agni": {"source_url": "https://example.com"}, "user_key": "y"}
        result = merge_user_metadata(existing, incoming)
        assert result["_agni"] == {
            "source_type": "s3",
            "bucket": "my-bucket",
            "source_url": "https://example.com",
        }
        assert result["user_key"] == "y"

    def test_agni_incoming_overwrites_conflicting_agni_keys(self):
        existing = {"_agni": {"status": "old"}}
        incoming = {"_agni": {"status": "new"}}
        result = merge_user_metadata(existing, incoming)
        assert result["_agni"]["status"] == "new"

    def test_agni_non_dict_incoming_treated_as_empty(self):
        existing = {"_agni": {"key": "value"}}
        incoming = {"_agni": "not-a-dict"}
        result = merge_user_metadata(existing, incoming)
        assert result["_agni"] == {"key": "value"}

    def test_does_not_mutate_existing(self):
        existing = {"a": 1, "_agni": {"x": 1}}
        incoming = {"a": 2, "_agni": {"y": 2}}
        original_existing = {"a": 1, "_agni": {"x": 1}}
        merge_user_metadata(existing, incoming)
        assert existing == original_existing


# =============================================================================
# set_agni_metadata
# =============================================================================


class TestSetAgniMetadata:
    def test_sets_key_on_none_metadata(self):
        result = set_agni_metadata(None, "source_type", "url")
        assert result == {"_agni": {"source_type": "url"}}

    def test_sets_key_on_empty_metadata(self):
        result = set_agni_metadata({}, "source_type", "s3")
        assert result == {"_agni": {"source_type": "s3"}}

    def test_sets_key_preserving_existing_user_metadata(self):
        metadata = {"user_key": "value"}
        result = set_agni_metadata(metadata, "source_type", "gcs")
        assert result["user_key"] == "value"
        assert result["_agni"]["source_type"] == "gcs"

    def test_sets_key_preserving_existing_agni_keys(self):
        metadata = {"_agni": {"existing_key": "keep"}}
        result = set_agni_metadata(metadata, "new_key", "added")
        assert result["_agni"] == {"existing_key": "keep", "new_key": "added"}

    def test_overwrites_existing_agni_key(self):
        metadata = {"_agni": {"status": "old"}}
        result = set_agni_metadata(metadata, "status", "new")
        assert result["_agni"]["status"] == "new"

    def test_returns_same_dict_reference(self):
        metadata = {"key": "value"}
        result = set_agni_metadata(metadata, "x", 1)
        assert result is metadata

    def test_handles_none_agni_value_in_metadata(self):
        metadata = {"_agni": None}
        result = set_agni_metadata(metadata, "key", "value")
        assert result["_agni"] == {"key": "value"}


# =============================================================================
# get_agni_metadata
# =============================================================================


class TestGetAgniMetadata:
    def test_returns_none_for_none_metadata(self):
        assert get_agni_metadata(None, "key") is None

    def test_returns_none_for_empty_metadata(self):
        assert get_agni_metadata({}, "key") is None

    def test_returns_none_when_agni_missing(self):
        assert get_agni_metadata({"user_key": "value"}, "key") is None

    def test_returns_none_when_agni_is_not_dict(self):
        assert get_agni_metadata({"_agni": "string"}, "key") is None

    def test_returns_none_when_key_not_in_agni(self):
        assert get_agni_metadata({"_agni": {"other": "value"}}, "key") is None

    def test_returns_value_for_existing_key(self):
        metadata = {"_agni": {"source_type": "url", "source_url": "https://example.com"}}
        assert get_agni_metadata(metadata, "source_type") == "url"
        assert get_agni_metadata(metadata, "source_url") == "https://example.com"

    def test_returns_falsy_values_correctly(self):
        metadata = {"_agni": {"count": 0, "flag": False, "empty": ""}}
        assert get_agni_metadata(metadata, "count") == 0
        assert get_agni_metadata(metadata, "flag") is False
        assert get_agni_metadata(metadata, "empty") == ""


# =============================================================================
# strip_agni_metadata
# =============================================================================


class TestStripAgniMetadata:
    def test_returns_none_for_none(self):
        assert strip_agni_metadata(None) is None

    def test_returns_empty_for_empty(self):
        result = strip_agni_metadata({})
        assert result is not None
        assert result == {}

    def test_strips_agni_key(self):
        metadata = {"user_key": "value", "_agni": {"source_type": "s3"}}
        result = strip_agni_metadata(metadata)
        assert result == {"user_key": "value"}
        assert "_agni" not in result

    def test_returns_copy_not_original(self):
        metadata = {"key": "value", "_agni": {"x": 1}}
        result = strip_agni_metadata(metadata)
        assert result is not metadata

    def test_preserves_all_non_agni_keys(self):
        metadata = {"a": 1, "b": "two", "c": [3], "_agni": {"internal": True}}
        result = strip_agni_metadata(metadata)
        assert result == {"a": 1, "b": "two", "c": [3]}

    def test_no_agni_key_returns_copy(self):
        metadata = {"key": "value"}
        result = strip_agni_metadata(metadata)
        assert result == {"key": "value"}
        assert result is not metadata

    def test_does_not_mutate_original(self):
        metadata = {"key": "value", "_agni": {"x": 1}}
        strip_agni_metadata(metadata)
        assert "_agni" in metadata


# =============================================================================
# RESERVED_AGNI_KEY constant
# =============================================================================


def test_reserved_agni_key_value():
    assert RESERVED_AGNI_KEY == "_agni"
