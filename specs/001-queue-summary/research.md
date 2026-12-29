# Evidence and design
Scout: walk/routes.json lists 41 routes. The union of recipients supplies ten visible rows, independent of inbox contents. walk/ledger.py transition admits only fixed routes and known subjects.
Bastion: replay the chain and compare derived rows before exposing counts. A corrupt record blocks output. The local user remains trusted.
Lens: emit a stable alphabetical list of recipient counts and one total. Avoid message references, digests and personal identifiers.
Atlas: reuse ledger.transaction and ledger.verify. Read one consistent snapshot. The short writer reservation can delay competing writes. A separate cache would create a stale second source.
