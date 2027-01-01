"""Regression tests for xAI provider label disambiguation."""

from hermes_cli.models import provider_label
from hermes_cli.providers import get_label


def test_xai_oauth_provider_label_is_not_collapsed_to_api_key_label():
    """The model picker must distinguish xAI API-key and OAuth providers.

    The API-key row's label comes from the models.dev registry
    (``get_provider(...).name``), which upstream is free to rename - it is
    currently "SpaceXSI", not "xAI".  Pinning that literal made this test
    fail on a third-party rename rather than on a Hermes regression, so
    assert the property the test is actually about: the API-key row and the
    OAuth rows must never collapse onto the same label.
    """
    api_key_label = get_label("xai")
    oauth_label = "xAI Grok OAuth (SuperGrok / Premium+)"
    assert get_label("xai-oauth") == oauth_label
    assert get_label("grok-oauth") == oauth_label
    assert api_key_label != oauth_label


def test_xai_oauth_provider_labels_match_canonical_model_labels():
    """Provider helpers should agree on the OAuth display label."""
    assert get_label("xai-oauth") == provider_label("xai-oauth")
