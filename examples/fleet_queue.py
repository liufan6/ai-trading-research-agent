"""Minimal fleet queue manager.

The operating rule this encodes: acceptance dispatches the next job.
When a machine delivers a job and the delivery passes verification, the
next prepared job for that machine is dispatched in the same round, and
every machine keeps a queue depth of at least two (current job + one
prepared next job). An idle machine at the end of an acceptance round is
a management failure, not a neutral state.

This is a sanitized, runnable sketch of the queue logic used to run a
small fleet of cloud workers for batch-shaped research jobs
(recomputations, audits, replays). No credentials, no private data.

Run: python3 fleet_queue.py
"""

from dataclasses import dataclass, field


@dataclass
class Job:
    name: str
    brief_ready: bool = False  # brief + inputs prepared, dispatchable in one message
    verified: bool = False     # delivery read and checked against the brief


@dataclass
class Machine:
    name: str
    current: Job | None = None
    prepared: list[Job] = field(default_factory=list)  # next jobs, briefs ready
    reserve: list[Job] = field(default_factory=list)   # thought-through backups

    @property
    def queue_depth(self) -> int:
        return (1 if self.current else 0) + len(self.prepared)

    def dispatch_next(self) -> Job | None:
        """Move the next prepared job into current. Reserve jobs are only
        promoted once their brief is prepared."""
        if self.current is not None:
            return None
        while self.prepared:
            job = self.prepared.pop(0)
            if job.brief_ready:
                self.current = job
                return job
        return None

    def accept_delivery(self, job: Job) -> Job | None:
        """Acceptance = verify the delivery, then dispatch the next job in
        the same round. Returns the newly dispatched job, or None if the
        machine is now idle (which must be reported, with a reason)."""
        assert self.current is job, "delivery does not match the running job"
        job.verified = True
        self.current = None
        return self.dispatch_next()

    def promote_reserve(self) -> None:
        """Prepare reserve jobs ahead of time so queue depth stays >= 2."""
        while self.queue_depth < 2 and self.reserve:
            job = self.reserve.pop(0)
            job.brief_ready = True  # brief + inputs packaged and checked
            self.prepared.append(job)


def demo() -> None:
    kaggle = Machine(
        name="kaggle",
        current=Job("replay-batch-42", brief_ready=True),
        prepared=[Job("audit-batch-41", brief_ready=True)],
        reserve=[Job("recompute-ledger-check"), Job("gap-census")],
    )
    print(f"{kaggle.name}: depth={kaggle.queue_depth} current={kaggle.current.name}")

    nxt = kaggle.accept_delivery(kaggle.current)
    print(f"accepted replay-batch-42 -> dispatched next: {nxt.name if nxt else 'IDLE (report!)'}")

    kaggle.promote_reserve()
    print(f"after promoting reserve: depth={kaggle.queue_depth} "
          f"prepared={[j.name for j in kaggle.prepared]}")


if __name__ == "__main__":
    demo()
