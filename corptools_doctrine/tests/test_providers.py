# Standard Library
import sys

# Django
from django.test import override_settings

# AA CorpTools Doctrine
from corptools_doctrine.providers import esi, logger
from corptools_doctrine.tests import AuthTestCase, NoSocketsTestCase


class TestEsiClient(AuthTestCase):
    @override_settings(DEBUG=False)
    def test_client_loads_with_debug_disabled(self):
        # when
        client = esi.client
        # then
        self.assertTrue(hasattr(client.Status, "GetStatus"))


class TestAppLogger(NoSocketsTestCase):
    def test_should_name_entry_after_calling_module(self):
        # when
        with self.assertLogs(logger.logger, level="INFO") as logs:
            logger.info("Queued %s updates", 1)
            line = sys._getframe().f_lineno - 1
        # then
        record = logs.records[0]
        self.assertEqual(record.name, __name__)
        self.assertEqual(record.lineno, line)
        self.assertEqual(
            record.getMessage(), "[AA Corp Tools Doctrine Checker] Queued 1 updates"
        )

    def test_should_keep_name_for_callers_outside_the_app(self):
        # given
        code = compile("logger.warning('outside')", "/other/module.py", "exec")
        # when
        with self.assertLogs(logger.logger, level="WARNING") as logs:
            exec(code, {"logger": logger})
        # then
        self.assertEqual(logs.records[0].name, "corptools_doctrine.providers")
