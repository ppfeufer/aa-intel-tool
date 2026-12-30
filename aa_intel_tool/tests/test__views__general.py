"""
Test auth_hooks
"""

# Standard Library
from http import HTTPStatus
from unittest.mock import patch

# Django
from django.contrib.messages.storage.fallback import FallbackStorage
from django.test import RequestFactory
from django.urls import reverse

# Alliance Auth
from allianceauth.tests.auth_utils import AuthUtils
from allianceauth.utils.testing import NoSocketsTestCase

# AA Intel Tool
from aa_intel_tool.exceptions import ParserError
from aa_intel_tool.models import Scan
from aa_intel_tool.tests.fixtures.randomise import random_id
from aa_intel_tool.views.general import index, intel_scan


class TestAccess(NoSocketsTestCase):
    """
    Test access
    """

    def setUp(self) -> None:
        """
        Set up groups and users
        """

        super().setUp()
        self.user_1001 = AuthUtils.create_member(username="Wesley_Crusher")
        AuthUtils.add_main_character_2(
            user=self.user_1001,
            name="Wesley Crusher",
            character_id=random_id(),
            corp_id=2001,
            corp_name="Starfleet Command",
            corp_ticker="SFC",
            alliance_id=3001,
            alliance_name="United Federation of Planets",
            disconnect_signals=True,
        )

        self.html_menu = f"""
            <li class="d-flex flex-wrap m-2 p-2 pt-0 pb-0 mt-0 mb-0 me-0 pe-0">
                <i class="nav-link fa-solid fa-clipboard-list fa-fw align-self-center me-3 active"></i>
                <a class="nav-link flex-fill align-self-center me-auto active" href="{reverse('aa_intel_tool:intel_tool_index')}">
                    Intel Parser
                </a>
            </li>
        """

        self.header_top = '<div class="navbar-brand">Intel Parser</div>'

        self.header_public_page = '<div class="navbar-brand">Intel Parser</div>'

    def test_access_to_index_for_logged_in_user(self):
        """
        Test should open the index view for logged-in user

        :return:
        :rtype:
        """

        self.client.force_login(user=self.user_1001)

        response = self.client.get(
            path=reverse(viewname="aa_intel_tool:intel_tool_index")
        )

        self.assertEqual(first=response.status_code, second=HTTPStatus.OK)
        # self.assertContains(response=response, text=self.html_menu, html=True)
        # self.assertContains(response=response, text=self.header_top, html=True)
        self.assertInHTML(
            needle=self.html_menu,
            haystack=response.content.decode(response.charset),
        )
        self.assertInHTML(
            needle=self.header_top,
            haystack=response.content.decode(response.charset),
        )

    def test_access_to_index_as_public_page(self):
        """
        Test should open the index view as public page

        :return:
        :rtype:
        """

        response = self.client.get(
            path=reverse(viewname="aa_intel_tool:intel_tool_index")
        )

        self.assertEqual(first=response.status_code, second=HTTPStatus.OK)
        # self.assertContains(response=response, text=self.header_public_page, html=True)
        self.assertInHTML(
            needle=self.header_public_page,
            haystack=response.content.decode(response.charset),
        )


class TestIndex(NoSocketsTestCase):
    """
    Test cases for the index view of the Intel Parser tool.
    """

    def setUp(self) -> None:
        """
        Set up the test environment for the index view tests.

        :return:
        """

        super().setUp()

        self.user = AuthUtils.create_member(username="Jean-Luc_Picard")

        AuthUtils.add_main_character_2(
            user=self.user,
            name="Jean-Luc Picard",
            character_id=random_id(),
            corp_id=2001,
            corp_name="Starfleet Command",
            corp_ticker="SFC",
            alliance_id=3001,
            alliance_name="United Federation of Planets",
            disconnect_signals=True,
        )

    def _request(self, method: str = "GET", data=None):
        """
        Create a mock request object for the index view tests.

        :param method:
        :param data:
        :return:
        """

        factory = RequestFactory()
        request = (
            factory.post(path="/", data=data)
            if method == "POST"
            else factory.get(path="/")
        )
        request.user = self.user
        request.session = {}
        request._messages = FallbackStorage(request)
        return request

    def test_post_invalid_form_renders_index(self) -> None:
        """
        Test that posting invalid form data renders the index view.

        :return:
        """

        view = index

        while hasattr(view, "__wrapped__"):
            view = view.__wrapped__

        response = view(
            request=self._request(
                method="POST",
                data={"eve_intel": ""},
            )
        )

        self.assertEqual(first=response.status_code, second=HTTPStatus.OK)

    def test_post_valid_data_redirects_to_scan(self) -> None:
        """
        Test that posting valid form data redirects to the scan view.

        :return:
        """

        view = index

        while hasattr(view, "__wrapped__"):
            view = view.__wrapped__

        with patch(
            "aa_intel_tool.views.general.parse_intel",
            return_value=123,
        ):
            response = view(
                request=self._request(
                    method="POST",
                    data={"eve_intel": "test data"},
                )
            )

        self.assertEqual(first=response.status_code, second=HTTPStatus.FOUND)

    def test_post_parser_error_redirects_to_index(self) -> None:
        """
        Test that posting data causing a ParserError redirects to the index view.

        :return:
        """

        view = index

        while hasattr(view, "__wrapped__"):
            view = view.__wrapped__

        with patch(
            "aa_intel_tool.views.general.parse_intel",
            side_effect=ParserError("bad data"),
        ):
            response = view(
                request=self._request(
                    method="POST",
                    data={"eve_intel": "bad data"},
                )
            )

        self.assertEqual(first=response.status_code, second=HTTPStatus.FOUND)

    def test_post_unexpected_error_redirects_to_index(self) -> None:
        """
        Test that posting data causing an unexpected error redirects to the index view.

        :return:
        """

        view = index

        while hasattr(view, "__wrapped__"):
            view = view.__wrapped__

        with patch(
            "aa_intel_tool.views.general.parse_intel",
            side_effect=RuntimeError("unexpected"),
        ):
            response = view(
                request=self._request(
                    method="POST",
                    data={"eve_intel": "bad data"},
                )
            )

        self.assertEqual(first=response.status_code, second=HTTPStatus.FOUND)


class TestIntelScan(NoSocketsTestCase):
    """
    Test cases for the intel_scan view.
    """

    def setUp(self) -> None:
        """
        Set up the test case by creating a user.

        :return:
        """

        super().setUp()

        self.user = AuthUtils.create_member(username="William_Riker")

    def test_missing_scan_redirects_to_index(self) -> None:
        """
        Test that requesting a missing scan redirects to the index view.

        :return:
        """

        view = intel_scan

        while hasattr(view, "__wrapped__"):
            view = view.__wrapped__

        request = RequestFactory().get(path="/")
        request.user = self.user
        request.session = {}
        request._messages = FallbackStorage(request)

        response = view(request=request, scan=0)

        self.assertEqual(first=response.status_code, second=HTTPStatus.FOUND)

    def test_supported_scan_renders_template(self) -> None:
        """
        Test that requesting a supported scan renders the appropriate template.

        :return:
        """

        view = intel_scan

        while hasattr(view, "__wrapped__"):
            view = view.__wrapped__

        scan = Scan.objects.create(
            scan_type="dscan",
            raw_data="test",
        )
        request = RequestFactory().get(path="/")
        request.user = self.user
        request.session = {}
        request._messages = FallbackStorage(request)

        response = view(request=request, scan=scan.pk)

        self.assertEqual(first=response.status_code, second=HTTPStatus.OK)

    def test_unsupported_scan_redirects_to_index(self) -> None:
        """
        Test that requesting an unsupported scan redirects to the index view.

        :return:
        """

        view = intel_scan

        while hasattr(view, "__wrapped__"):
            view = view.__wrapped__

        scan = Scan.objects.create(
            scan_type="unknown",
            raw_data="test",
        )
        request = RequestFactory().get(path="/")
        request.user = self.user
        request.session = {}
        request._messages = FallbackStorage(request)

        response = view(request=request, scan=scan.pk)

        self.assertEqual(first=response.status_code, second=HTTPStatus.FOUND)
