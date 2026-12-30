"""ProcureLedger: typed event version migration and deterministic replay."""
from __future__ import annotations
import argparse, json
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from typing import Annotated, Literal
from pydantic import (BaseModel, ConfigDict, Field, TypeAdapter, ValidationError,
                      AwareDatetime, field_validator, model_validator, computed_field)

class Contract(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid", frozen=True)
EventID = Annotated[str, Field(pattern=r"^[A-Z0-9-]{2,32}$")]
Count = Annotated[int, Field(gt=0, le=100000)]
Cents = Annotated[int, Field(ge=0, le=100000000)]
Currency = Literal["USD", "PKR", "EUR"]

class Envelope(Contract):
    event_id: EventID
    order_id: EventID
    sequence: Count
    occurred_at: AwareDatetime

class OrderedV1(Envelope):
    schema_version: Literal["1"]
    kind: Literal["ordered"]
    quantity: Count
    unit_price: Annotated[str, Field(pattern=r"^[0-9]{1,6}\.[0-9]{2}$")]
    currency: Currency

class Ordered(Envelope):
    schema_version: Literal["2"]
    kind: Literal["ordered"]
    quantity: Count
    unit_price_cents: Cents
    currency: Currency
    approved_budget_cents: Cents | None = None
    @model_validator(mode="after")
    def ensure_budget(self):
        if self.approved_budget_cents is not None and self.total_value_cents > self.approved_budget_cents:
            raise ValueError("order_value_exceeds_budget")
        return self
    @computed_field
    @property
    def total_value_cents(self) -> int:
        return self.quantity * self.unit_price_cents

class Received(Envelope):
    schema_version: Literal["2"]
    kind: Literal["received"]
    quantity: Count

class Cancelled(Envelope):
    schema_version: Literal["2"]
    kind: Literal["cancelled"]
    reason: str = Field(min_length=3, max_length=120)
    @field_validator("reason")
    @classmethod
    def reason_not_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("reason_required")
        return value

CurrentEvent = Annotated[Ordered | Received | Cancelled, Field(discriminator="kind")]
Incoming = Annotated[OrderedV1 | CurrentEvent, Field(discriminator="schema_version")]
incoming_adapter = TypeAdapter(Incoming)
event_adapter = TypeAdapter(CurrentEvent)

def decode_event(text: str) -> CurrentEvent:
    # Check duplicate keys/non-finite constants before strict JSON-mode validation.
    def unique(pairs):
        out = {}
        for k, v in pairs:
            if k in out:
                raise ValueError("duplicate_key")
            out[k] = v
        return out
    def invalid(_):
        raise ValueError("nonfinite_number")
    json.loads(text, object_pairs_hook=unique, parse_constant=invalid)
    event = incoming_adapter.validate_json(text)
    if isinstance(event, OrderedV1):
        fields = event.model_dump(exclude={"unit_price", "schema_version"})
        # Legacy fixed decimal string becomes exact integer cents, no float.
        return Ordered(schema_version="2", unit_price_cents=int(Decimal(event.unit_price)*100), **fields)
    return event

def canonical_json(event: CurrentEvent) -> str:
    return event.model_dump_json(exclude_computed_fields=True)

class OrderState(Contract):
    order_id: EventID
    sequence: Count
    occurred_at: AwareDatetime
    status: Literal["open", "partial", "complete", "cancelled"]
    ordered_quantity: Count
    received_quantity: int = Field(ge=0)
    total_value_cents: int = Field(ge=0)
    currency: Currency
    @model_validator(mode="after")
    def validate_quantity_status(self):
        if self.received_quantity > self.ordered_quantity:
            raise ValueError("over_receipt")
        expected = ("complete" if self.received_quantity == self.ordered_quantity else
                    "partial" if self.received_quantity else "open")
        if self.status == "cancelled":
            if self.received_quantity != 0:
                raise ValueError("cannot_cancel_received_order")
        elif self.status != expected:
            raise ValueError("status_inconsistent")
        return self

class DomainError(ValueError):
    """A valid event is not necessarily permitted in its order state."""

class Ledger:
    def __init__(self):
        self.orders: dict[str, OrderState] = {}
        self.seen: dict[str, str] = {}
    def apply(self, event: CurrentEvent) -> str:
        key = event.event_id
        payload = canonical_json(event)
        if key in self.seen:
            if self.seen[key] != payload:
                raise DomainError("event_id_conflict")
            return "duplicate"
        old = self.orders.get(event.order_id)
        if isinstance(event, Ordered):
            if old or event.sequence != 1:
                raise DomainError("first_event_must_be_sequence_one_order")
            candidate = OrderState(order_id=event.order_id, sequence=event.sequence,
                                   occurred_at=event.occurred_at, status="open",
                                   ordered_quantity=event.quantity, received_quantity=0,
                                   total_value_cents=event.total_value_cents, currency=event.currency)
        else:
            if old is None:
                raise DomainError("unknown_order")
            if old.status in {"cancelled", "complete"}:
                raise DomainError("closed_order")
            if event.sequence != old.sequence + 1:
                raise DomainError("sequence_gap")
            if event.occurred_at < old.occurred_at:
                raise DomainError("timestamp_reversal")
            update = old.model_dump()
            update.update(sequence=event.sequence, occurred_at=event.occurred_at)
            if isinstance(event, Received):
                result = old.received_quantity + event.quantity
                if result > old.ordered_quantity:
                    raise DomainError("over_receipt")
                update.update(received_quantity=result,status="complete" if result == old.ordered_quantity else "partial")
            else:
                if old.received_quantity > 0:
                    raise DomainError("cannot_cancel_received_order")
                update.update(status="cancelled")
            # model_copy(update=...) bypasses validation; rebuild the candidate.
            candidate = OrderState.model_validate(update)
        # Mutate only after all validation and domain checks succeed.
        self.orders[event.order_id] = candidate
        self.seen[key] = payload
        return "accepted"
    def snapshot(self) -> dict:
        return {k:v.model_dump(mode="json") for k,v in sorted(self.orders.items())}

def replay(lines: list[str]) -> dict:
    ledger = Ledger()
    rejected = []
    accepted = duplicates = 0
    for i,line in enumerate(lines,1):
        try:
            if len(line.encode("utf-8")) > 16384:
                raise DomainError("oversize_record")
            status = ledger.apply(decode_event(line))
            accepted += status == "accepted"
            duplicates += status == "duplicate"
        except ValidationError as exc:
            rejected.append({"line":i,"codes":[e["type"] for e in exc.errors(include_input=False,include_url=False,include_context=False)]})
        except DomainError as exc:
            rejected.append({"line":i,"codes":[str(exc)]})
        except (ValueError, RecursionError):
            rejected.append({"line":i,"codes":["malformed_input"]})
    return {"accepted":accepted,"duplicates":duplicates,"rejected":rejected,"orders":ledger.snapshot()}

def fixture(kind="ordered", **updates):
    common={"event_id":"EV-01","order_id":"PO-01","schema_version":"1","kind":"ordered",
            "sequence":1,"occurred_at":"2026-01-10T09:00:00Z","quantity":4,"unit_price":"12.50","currency":"USD"}
    if kind != "ordered":
        common={"event_id":"EV-02","order_id":"PO-01","schema_version":"2","kind":kind,
                "sequence":2,"occurred_at":"2026-01-10T10:00:00Z"}
        common.update(quantity=2) if kind=="received" else common.update(reason="not required")
    common.update(updates)
    return json.dumps(common)
def demo():
    base=fixture()
    return replay([base,base,fixture("received"),fixture("received",event_id="EV-03",sequence=3,quantity=99),
                   fixture("received",event_id="EV-04",sequence=3,quantity=2)])
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input",nargs="?",type=Path,help="Optional small JSONL event file")
    parser.add_argument("--schema",action="store_true",help="Print the migration input JSON schema")
    args=parser.parse_args()
    if args.schema:
        result=incoming_adapter.json_schema()
    elif args.input:
        with args.input.open("rb") as source:
            raw=source.read(512*1024+1)
        if len(raw)>512*1024:parser.error("input exceeds 512 KiB")
        try: lines=raw.decode("utf-8").splitlines()
        except UnicodeError:parser.error("UTF-8 JSONL required")
        result=replay(lines)
    else:result=demo()
    print(json.dumps(result,indent=2))
if __name__=="__main__":main()
