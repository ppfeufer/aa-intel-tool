"""
Test template tags for Alliance Auth Intel Tool
"""

# Standard Library
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

# Django
from django.test import override_settings

# Alliance Auth
from allianceauth.utils.testing import NoSocketsTestCase

# AA Intel Tool
from aa_intel_tool.templatetags.aa_intel_tool import intel_tool_sri


class TestIntelToolSri(NoSocketsTestCase):
    """
    Test the intel_tool_sri template tag
    """

    @patch("aa_intel_tool.templatetags.aa_intel_tool.sri")
    def test_uses_sri_attrs_when_available(self, mock_sri) -> None:
        """
        Test the django-sri >= 1 sri_attrs branch
        """

        mock_sri.sri_attrs.return_value = (
            'integrity="sha384-test" crossorigin="anonymous"'
        )

        result = intel_tool_sri(path="css/aa-intel-tool.min.css")

        self.assertEqual(
            first=result,
            second='integrity="sha384-test" crossorigin="anonymous"',
        )
        mock_sri.sri_attrs.assert_called_once_with("css/aa-intel-tool.min.css")

    @override_settings(USE_SRI=False)
    @patch(
        "aa_intel_tool.templatetags.aa_intel_tool.sri",
        new=SimpleNamespace(),
    )
    def test_returns_empty_when_sri_disabled(self) -> None:
        """
        Test the legacy branch with SRI disabled
        """

        result = intel_tool_sri(path="css/aa-intel-tool.min.css")

        self.assertEqual(first=result, second="")

    @override_settings(USE_SRI=True)
    @patch("aa_intel_tool.templatetags.aa_intel_tool.flatatt")
    def test_returns_integrity_attributes_when_sri_enabled(self, mock_flatatt) -> None:
        """
        Test the legacy branch with SRI enabled
        """

        mock_flatatt.return_value = 'integrity="sha384-test" crossorigin="anonymous"'
        mock_sri_integrity_static = MagicMock(return_value="sha384-test")
        legacy_sri = SimpleNamespace(sri_integrity_static=mock_sri_integrity_static)

        with patch(
            "aa_intel_tool.templatetags.aa_intel_tool.sri",
            new=legacy_sri,
        ):
            result = intel_tool_sri(path="css/aa-intel-tool.min.css")

        self.assertEqual(
            first=result,
            second='integrity="sha384-test" crossorigin="anonymous"',
        )
        mock_sri_integrity_static.assert_called_once_with("css/aa-intel-tool.min.css")
        mock_flatatt.assert_called_once_with(
            {"integrity": "sha384-test", "crossorigin": "anonymous"}
        )
