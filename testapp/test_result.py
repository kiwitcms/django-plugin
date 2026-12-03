# Copyright (c) 2026 Alexander Todorov <atodorov@otb.bg>
#
# Licensed under the GPLv3: https://www.gnu.org/licenses/gpl.html

from io import StringIO
from unittest.mock import MagicMock

from django.test import SimpleTestCase
from tcms_api.plugin_helpers import TestCase, get_test_case_fields

from tcms_django_plugin.result import TestResult


class DecoratedTest(SimpleTestCase):
    @TestCase(id=45, summary="Guest can apply a coupon at checkout")
    def decorated(self):
        pass


class StartTestTestCase(SimpleTestCase):
    def test_decorated_method_is_passed_to_backend(self):
        result = TestResult(StringIO(), descriptions=False, verbosity=0)
        result.backend = MagicMock()
        result.backend.plan_id = 1
        result.backend.run_id = 2
        result.backend.test_case_get_or_create.return_value = ({"id": 45}, False)
        result.backend.add_test_case_to_run.return_value = []

        test = DecoratedTest("decorated")
        result.startTest(test)

        args, _ = result.backend.test_case_get_or_create.call_args
        self.assertEqual(args[0], result.getDescription(test))
        self.assertEqual(
            get_test_case_fields(args[1]),
            {"id": 45, "summary": "Guest can apply a coupon at checkout"},
        )
