"""Synthetic-only tests; no network or credentials."""
import unittest
from collectors.ontap_collector import ONTAPCollector, CollectionUnavailable
from collectors.ontap_rest_shared import parse_iso_duration, code_de_sortie


class CollectorTests(unittest.TestCase):
    def test_resource_mapping(self):
        paths = []
        def read(path):
            paths.append(path)
            return [{'synthetic': True}]
        result = ONTAPCollector(read).collect_all()
        self.assertEqual(result['vendor'], 'netapp-ontap')
        self.assertEqual(paths, ['/api/storage/volumes', '/api/support/ems/events',
                                 '/api/storage/aggregates', '/api/snapmirror/relationships'])
        self.assertEqual(result['capacity'], [{'synthetic': True}])

    def test_no_io_on_construction(self):
        def forbidden(path):
            self.fail('unexpected call')
        ONTAPCollector(forbidden)

    def test_failure_is_not_empty_success(self):
        def read(path):
            raise RuntimeError('SYNTHETIC_TRANSPORT_DETAIL')
        with self.assertRaises(CollectionUnavailable) as raised:
            ONTAPCollector(read).collect_all()
        self.assertEqual(str(raised.exception), 'COLLECTION_UNAVAILABLE')
        self.assertIsNone(raised.exception.__context__)

    def test_invalid_response(self):
        for response in (None, {}, 'invalid', [None]):
            with self.subTest(response=response):
                with self.assertRaises(CollectionUnavailable):
                    ONTAPCollector(lambda path: response).collect_capacity()

    def test_explicit_empty_records(self):
        self.assertEqual(ONTAPCollector(lambda path: []).collect_volumes(), [])

    def test_duration(self):
        self.assertEqual(parse_iso_duration('P1DT2H3M4S'), 93784)
        self.assertEqual(parse_iso_duration('PT0S'), 0)

    def test_bad_duration_is_not_zero(self):
        for value in ('', 'P', 'PT', 'P1DT', 'PT2Hgarbage', 'P1M', None):
            with self.subTest(value=value), self.assertRaises(ValueError):
                parse_iso_duration(value)

    def test_missing_collection_is_incomplete(self):
        for data in ({}, {'sections_absentes': None}, {'sections_absentes': ['capacity']}):
            self.assertEqual(code_de_sortie(data), 2)
        self.assertEqual(code_de_sortie({'sections_absentes': []}), 0)
