import json, unittest, socket
from unittest.mock import patch
from pydantic import ValidationError
from project import (Ledger, DomainError, Ordered, decode_event, fixture, canonical_json,
                     incoming_adapter, replay, demo)

class LedgerTests(unittest.TestCase):
    def setUp(self):
        self.net=patch.object(socket.socket,"connect",side_effect=AssertionError("network forbidden"));self.net.start()
    def tearDown(self):self.net.stop()
    def ordered2(self, **kwargs):
        row=json.loads(fixture())
        row.pop("unit_price")
        row.update(schema_version="2",unit_price_cents=1250,**kwargs)
        return json.dumps(row)
    def test_migrate_exact_cents(self):
        event=decode_event(fixture(unit_price="0.29",quantity=3))
        self.assertIsInstance(event,Ordered)
        self.assertEqual((event.unit_price_cents,event.total_value_cents),(29,87))
    def test_round_trip(self):
        x=decode_event(fixture())
        y=decode_event(canonical_json(x))
        self.assertEqual(x,y)
        self.assertNotIn("total_value_cents",canonical_json(x))
    def test_discriminator_schema(self):
        schema=incoming_adapter.json_schema()
        self.assertEqual(schema["discriminator"]["propertyName"],"schema_version")
        self.assertIn("Ordered",schema["$defs"])
    def test_strict_numbers(self):
        for value in ["4",True,4.0]:
            with self.assertRaises(ValidationError):decode_event(fixture(quantity=value))
    def test_naive_timestamp(self):
        with self.assertRaises(ValidationError):decode_event(fixture(occurred_at="2026-01-10T09:00:00"))
    def test_unknown_version(self):
        with self.assertRaises(ValidationError):decode_event(fixture(schema_version="9"))
    def test_budget(self):
        with self.assertRaises(ValidationError):decode_event(self.ordered2(approved_budget_cents=100))
        self.assertEqual(decode_event(self.ordered2(approved_budget_cents=5000)).total_value_cents,5000)
    def test_decimal_precision(self):
        for bad in ["12.555","1e3","-1.00"]:
            with self.assertRaises(ValidationError):decode_event(fixture(unit_price=bad))
    def test_no_extra(self):
        with self.assertRaises(ValidationError):decode_event(fixture(secret="do-not-expose"))
    def test_duplicate_key(self):
        self.assertEqual(replay(['{"kind":"ordered","kind":"received"}'])["rejected"][0]["codes"],["malformed_input"])
    def test_idempotency_and_conflict(self):
        ledger=Ledger();base=decode_event(fixture())
        self.assertEqual(ledger.apply(base),"accepted")
        self.assertEqual(ledger.apply(base),"duplicate")
        with self.assertRaisesRegex(DomainError,"event_id_conflict"):ledger.apply(decode_event(fixture(quantity=5)))
        self.assertEqual(ledger.orders["PO-01"].ordered_quantity,4)
    def test_cancel_open(self):
        ledger=Ledger();ledger.apply(decode_event(fixture()))
        ledger.apply(decode_event(fixture("cancelled")))
        self.assertEqual(ledger.orders["PO-01"].status,"cancelled")
    def test_reject_cancel_partial(self):
        ledger=Ledger();ledger.apply(decode_event(fixture()));ledger.apply(decode_event(fixture("received")))
        before=ledger.snapshot()
        with self.assertRaisesRegex(DomainError,"cannot_cancel_received_order"):
            ledger.apply(decode_event(fixture("cancelled",event_id="EV-03",sequence=3)))
        self.assertEqual(ledger.snapshot(),before)
    def test_sequence_gap_and_unknown_order(self):
        ledger=Ledger()
        with self.assertRaisesRegex(DomainError,"unknown_order"):ledger.apply(decode_event(fixture("received")))
        ledger.apply(decode_event(fixture()))
        with self.assertRaisesRegex(DomainError,"sequence_gap"):ledger.apply(decode_event(fixture("received",sequence=3)))
    def test_timestamp_reversal(self):
        ledger=Ledger();ledger.apply(decode_event(fixture()))
        with self.assertRaisesRegex(DomainError,"timestamp_reversal"):
            ledger.apply(decode_event(fixture("received",occurred_at="2026-01-09T09:00:00Z")))
    def test_atomic_repair(self):
        x=demo()
        self.assertEqual((x["accepted"],x["duplicates"],len(x["rejected"])),(3,1,1))
        self.assertEqual(x["orders"]["PO-01"]["status"],"complete")
        self.assertEqual(x["orders"]["PO-01"]["received_quantity"],4)
        self.assertEqual(x["orders"]["PO-01"]["sequence"],3)
    def test_rejection_does_not_leak_input(self):
        x=replay([fixture(secret="very-sensitive")])
        self.assertNotIn("very-sensitive",json.dumps(x))
    def test_cannot_receive_closed(self):
        ledger=Ledger();ledger.apply(decode_event(fixture()));ledger.apply(decode_event(fixture("received",quantity=4)))
        with self.assertRaisesRegex(DomainError,"closed_order"):
            ledger.apply(decode_event(fixture("received",event_id="EV-03",sequence=3)))

if __name__=="__main__":unittest.main()
