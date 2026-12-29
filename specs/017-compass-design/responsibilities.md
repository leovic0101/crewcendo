# Proposed accountability for ForgeMind M0-02

This is a follow-up to the sealed review, outside the model responses. No human has been assigned. A component can enforce a rule. A human engineering owner must answer for the risk and evidence. Agent names indicate support only. Approval and risk acceptance stay with the human owner.

| Risk | Proposed accountable human role | Supporting roles | Evidence to inspect |
|---|---|---|---|
| injection | AI integration lead | Forge, Bastion | Hostile header and filename excluded from requests |
| fabrication | Data integrity lead | Atlas, Probe | Independent valid-ID forgery, collusion and invented-key tests |
| csrf | Web security lead | Forge, Bastion | Missing token and wrong origin rejected separately |
| host | Web security lead | Forge, Probe | Rebinding and invalid Host each denied |
| session | Identity lead | Bastion, Probe | Copied cookie and replay fail while a fresh valid proof succeeds |
| script | Console engineering lead | Forge, Lens | Hostile filename remains inert and a legitimate control works |
| mesh | Geometry lead | Atlas, Probe | Isolated malformed and excessive inputs fail safely |
| endpoint | Inference operations lead | Anchor, Bastion | Out-of-policy targets rejected before disclosure |
| export | Storage lead | Forge, Probe | Path, replacement and power-loss cases preserve originals |
| revision | Data integrity lead | Atlas, Probe | Competing units, restart and withdrawal cannot revive authority |
| promotion | Release manager | Anchor, Sentinel | A development demonstration cannot produce a release receipt |
| dependency | Supply chain lead | Anchor, Bastion | Tampered package and privilege expansion independently refused |
| lan | Network operations lead | Anchor, Probe | No remote session or production device route |
| controller | Device safety lead | Atlas, Bastion | Substitution and raw commands produce zero device calls |
| fixture signer | Release security lead | Anchor, Sentinel | Correctly signed altered record rejected against independent inventory |

One maintainer may cover multiple ordinary engineering roles. The person controlling the fixture signature cannot also approve the independent reference pin under this proposal. If separate custody is unavailable, leave export disabled. The release manager must confirm ownership, proof of separation and recovery before enabling any affected capability. No live identity, secret or grant belongs in this document.
