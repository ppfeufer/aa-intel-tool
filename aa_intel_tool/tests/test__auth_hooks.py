"""
Test auth_hooks
"""

# Standard Library
from http import HTTPStatus

# Django
from django.urls import reverse

# Alliance Auth
from allianceauth.tests.auth_utils import AuthUtils
from allianceauth.utils.testing import NoSocketsTestCase

# AA Intel Tool
from aa_intel_tool.tests.fixtures.randomise import random_id


class TestAuthHooks(NoSocketsTestCase):
    """
    Test the app hook into allianceauth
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
                <i class="nav-link fa-solid fa-clipboard-list fa-fw align-self-center me-3 "></i>
                <a class="nav-link flex-fill align-self-center me-auto" href="{reverse('aa_intel_tool:intel_tool_index')}">
                    Intel Parser
                </a>
            </li>
        """

        self.header_public_page = '<div class="navbar-brand">Intel Parser</div>'

    def test_render_hook_with_user_logged_in(self):
        """
        Test should show the link to the app in the navigation to user with access

        :return:
        :rtype:
        """

        self.client.force_login(user=self.user_1001)

        response = self.client.get(path=reverse(viewname="authentication:dashboard"))

        self.assertEqual(first=response.status_code, second=HTTPStatus.OK)
        # self.assertContains(response=response, text=self.html_menu, html=True)
        self.assertInHTML(
            needle=self.html_menu,
            haystack=response.content.decode(response.charset),
        )

    def test_render_hook_with_public_page(self):
        """
        Test should show the public page

        :return:
        :rtype:
        """

        response = self.client.get(
            path=reverse(viewname="aa_intel_tool:intel_tool_index")
        )

        self.assertEqual(first=response.status_code, second=HTTPStatus.OK)
        # self.assertContains(response=response, text=self.header, html=True)
        self.assertInHTML(
            needle=self.header_public_page,
            haystack=response.content.decode(response.charset),
        )
