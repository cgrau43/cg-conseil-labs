"""Generated markers only: no actual environment values."""
import unittest
from qualification.scan_publication import risks


class ScanTests(unittest.TestCase):
    def test_addresses(self):
        value = '.'.join(str(n) for n in (192, 0, 2, 1))
        self.assertIn('ADDRESS_IPV4', risks(value))

    def test_credential_assignment(self):
        value = 'client_' + 'secret' + ' = ' + repr('SYNTHETIC_ONLY')
        self.assertIn('ASSIGNED_CREDENTIAL', risks(value))

    def test_private_terms_case_insensitive(self):
        self.assertEqual(risks('fictional ORGANIZATION', ['organization']), ['PRIVATE_TERM'])

    def test_no_match_values_returned(self):
        marker = 'FICTITIOUS_SENSITIVE_VALUE'
        self.assertNotIn(marker, repr(risks(marker, [marker])))

    def test_normal_document(self):
        self.assertEqual(risks('A generic storage architecture.'), [])

    def test_short_acronym_requires_boundary(self):
        self.assertEqual(risks('EXAMPLE', ['AMP']), [])
        self.assertEqual(risks('AMP', ['AMP']), ['PRIVATE_TERM'])

    def test_allowed_public_url(self):
        self.assertEqual(risks('See https://cg-conseil.com for details.'), [])

    def test_unknown_url_requires_review(self):
        url = 'https://' + 'example.invalid/path'
        self.assertIn('URL_REVIEW', risks('See ' + url))

    def test_allowed_linkedin_url(self):
        self.assertEqual(
            risks('Page https://www.linkedin.com/company/cg-conseil-infra'),
            [],
        )
