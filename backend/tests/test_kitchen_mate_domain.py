import unittest
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from backend.kitchen_mate.domain import Observation, RecommendationStatus, StockStatus, predict, resolve_action, respond

class DomainTests(unittest.TestCase):
    def test_sparse_history_does_not_invent_prediction(self):
        self.assertIsNone(predict(Decimal('2'), []).days_remaining)

    def test_recorded_zero(self):
        self.assertTrue(predict(Decimal('0'), []).might_run_out)

    def test_observed_use(self):
        t = datetime(2026, 1, 1, tzinfo=timezone.utc)
        history = [Observation(t+timedelta(days=i), Decimal(3-i)) for i in range(3)]
        self.assertEqual(predict(Decimal(1), history).days_remaining, 1)

    def test_queue_back_does_not_claim_restock(self):
        self.assertEqual(resolve_action('queue_back', StockStatus.DISMISSED, Decimal(0)), StockStatus.OUT)

    def test_restock_needs_quantity(self):
        with self.assertRaises(ValueError):
            resolve_action('restock', StockStatus.OUT, Decimal(0))

    def test_postpone_is_explicit(self):
        t = datetime(2026, 1, 1, tzinfo=timezone.utc)
        self.assertEqual(respond(RecommendationStatus.PENDING, 'postpone', t)[1], t+timedelta(days=3))
