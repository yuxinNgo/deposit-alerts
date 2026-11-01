from dataclasses import dataclass


@dataclass(frozen=True)
class DepositEvent:
    escrow_id: str
    event_type: str
    amount_xlm: float


def dedup_key(event: DepositEvent) -> str:
    return f"{event.escrow_id}:{event.event_type}".lower()


def should_notify(event: DepositEvent, min_amount: float = 10.0) -> bool:
    if event.event_type in ("DISPUTE_OPENED", "REFUND_APPROVED", "RELEASE_COMPLETED"):
        return True
    return event.amount_xlm >= min_amount
