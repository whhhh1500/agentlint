# Survey of the listed agentic websites (2026-12-06 15:29 UTC)

AgentLint CLI run on every network in [agentic_websites.md](https://github.com/cognizant-ai-labs/agentic-web/blob/main/docs/agentic_websites.md).

- Networks listed: **83**; reachable and parsed: **83**; errors/timeouts: **0**
- Fail at least one MUST check (not Stage One conformant): **7**
- Clean (no failure or warning): **21**

## Most common findings

| Check | What it means | Sites |
|---|---|---|
| NET-12 | The front agent knows what to do when another site runs it | 42 |
| NET-10 | At least two agents (front agent plus a specialist) | 32 |
| MAN-08 | Peer policy is closed with explicit allowed peers | 10 |
| NET-06 | Every agent has a function description and a tools list | 6 |
| BRG-01 | The action bridge page loads for callers | 5 |
| LNK-02 | links.json bindings point to valid peer-network URLs | 4 |
| NET-04 | The network passes the reference runtime's validator | 4 |
| MAN-01 | agent-manifest.json is published at the site base | 3 |
| MAN-02 | Other origins can read agent-manifest.json (CORS) | 3 |
| NET-07 | Callable agents expose JSON Schema inputs | 3 |
| LNK-01 | links.json is published and readable by other origins | 2 |
| MAN-06 | The manifest publishes LLM router metadata | 1 |

## Per site

| Site | Score | MUST failures | Other findings |
|---|---|---|---|
| [The Open Agentic Web Challenge](https://worldwideagenticweb.org/wp-content/plugins/wwaw-agent-widget/assets/worldwide_agentic_web_widget/v1.0.9/worldwide_agentic_web_widget) | 0 | MAN-01, MAN-02 | — |
| [Deadline Desk](https://deadline-desk-agent.vercel.app/deadline_desk) | 0 | MAN-01, MAN-02 | — |
| [Spare Hours](https://spare-hours-agent.vercel.app/spare_hours) | 0 | MAN-01, MAN-02 | — |
| [SVA Open Agentic Web Node](https://eyeoverthink.github.io/sva-agentic-web/sva_verifier_hub) | 80 | MAN-06, NET-04 | BRG-01, LNK-02, MAN-08, NET-07, NET-12, NET-13 |
| [AgenticFab](https://kietvt3195.github.io/agentic-fab/agentic_fab) | 87 | NET-04 | BRG-01, LNK-01, MAN-08, NET-12 |
| [Extension Release Review](https://extension-release-review.defcronyke.workers.dev/agent/extension_release_review) | 87 | — | BRG-01, LNK-01, NET-06, NET-10, NET-12 |
| [AegisWeave](https://pecopeko.github.io/aegisweave/aegisweave_hub) | 88 | NET-04 | BRG-01, LNK-02, MAN-08, NET-12 |
| [NandaSeal Trust Studio](https://cocvn157.github.io/nanda-seal/nanda_seal_verifier) | 92 | — | MAN-08, NET-06, NET-12 |
| [ScopeGate Studio](https://cocvn157.github.io/scopegate-studio/scopegate_broker) | 92 | — | MAN-08, NET-06, NET-12 |
| [MeshWeave Studio](https://cocvn157.github.io/meshweave-studio/meshweave_composer) | 92 | — | MAN-08, NET-06, NET-12 |
| [BacaJelas](https://bacajelas-agentic.web.app/bacajelas) | 93 | — | BRG-01, LNK-02, MAN-08, NET-12 |
| [Bounty Desk](https://jdz-green.github.io/bounty-desk/bounty_desk) | 93 | — | NET-06, NET-12 |
| [RxGuard Commons](https://ihnpop.github.io/rxguard-commons/rxguard_commons) | 93 | NET-04 | NET-12 |
| [TripSteward Concierge](https://pnrs.is-a.dev/tripsteward/tripsteward_concierge) | 93 | — | NET-06, NET-12 |
| [CityGlide Autonomous Fleet](https://pnrs.is-a.dev/rides/cityglide_transfer) | 95 | — | MAN-08, NET-10, NET-12 |
| [MetroPass Experiences](https://pnrs.is-a.dev/experiences/metropass_experiences) | 95 | — | MAN-08, NET-10, NET-12 |
| [Overlap](https://overlap-ana.vercel.app/overlap_pass) | 97 | — | NET-10, NET-12 |
| [Kasirku — Rumah Arny](https://kasirku.trade/toko/rumah-arny/shop_assistant) | 97 | — | NET-10, NET-12 |
| [BEZEN Reader](https://bezen-reader.netlify.app/bezen_reader) | 97 | — | MAN-08, NET-12 |
| [Disruption Ledger](https://disruption-ledger.bedir-ai.workers.dev/disruption_verifier) | 97 | — | NET-07, NET-12 |
| [Endpoint Primer](https://endpoint-primer.pages.dev/endpoint_primer) | 97 | — | NET-10, NET-12 |
| [Pricing Beacon](https://pricing-beacon-hub.github.io/pricing_beacon) | 97 | — | NET-10, NET-12 |
| [Petri](https://petri-agents.vercel.app/petri) | 97 | — | NET-10, NET-12 |
| [Ankommen registration guide](https://ankommen-registration.pages.dev/registration_desk) | 97 | — | NET-10, NET-12 |
| [Ankommen health insurance guide](https://ankommen-insurance.pages.dev/insurance_desk) | 97 | — | NET-10, NET-12 |
| [Ankommen bank account guide](https://ankommen-bank.pages.dev/bank_desk) | 97 | — | NET-10, NET-12 |
| [Ankommen residence permit guide](https://ankommen-permit.pages.dev/permit_desk) | 97 | — | NET-10, NET-12 |
| [CommonTable official creditors desk](https://commontable-occ.pages.dev/occ_desk) | 97 | — | NET-10, NET-12 |
| [CommonTable bondholders desk](https://commontable-bondholders.pages.dev/bondholders_desk) | 97 | — | NET-10, NET-12 |
| [CommonTable Ethiopia desk](https://commontable-ethiopia.pages.dev/ministry_desk) | 97 | — | NET-10, NET-12 |
| [CommonTable IMF desk](https://commontable-imf.pages.dev/imf_desk) | 97 | — | NET-10, NET-12 |
| [Agent Porter](https://agent-porter-site.vercel.app/agent_porter) | 97 | — | NET-10, NET-12 |
| [Agent Atlas](https://agent-atlas-phi.vercel.app/agent_atlas) | 98 | — | NET-10 |
| [Agent Crash Test](https://d3c7h3snp0n4hj.cloudfront.net/agent_crash_test) | 98 | — | NET-12 |
| [Citation Mirror](https://citation-mirror.vercel.app/citation_mirror) | 98 | — | NET-12 |
| [FactGate](https://factgate.vercel.app/factgate) | 98 | — | NET-12 |
| [Recalled?](https://chen931222.github.io/recalled/recall_check) | 98 | — | NET-10 |
| [Memory Policy Audit](https://skybleak333.github.io/memory-policy-audit/agents/policy_audit) | 98 | — | NET-12 |
| [Rayo](https://akshit9162.github.io/rayo/rayo) | 98 | — | NET-10 |
| [RungLab Trust Peer](https://agentic.runglab.dev/runglab_trust_peer) | 98 | — | NET-12 |
| [VoiceLoom](https://linhnguyen-gt.github.io/voiceloom/voiceloom) | 98 | — | NET-10 |
| [FlightRights Desk](https://flightrights-desk.bedir-ai.workers.dev/flightrights_desk) | 98 | — | NET-07 |
| [AgentGuard](https://ahmed-za55.github.io/agentguard/agentguard) | 98 | — | NET-12 |
| [TrustDesk](https://ghea12.github.io/trustdesk/trustdesk) | 98 | — | NET-12 |
| [VektorZero Labs](https://labs.ecosy.pro/vektorzero_security) | 98 | — | NET-12 |
| [Lantern Lane](https://jottuyhoa2-beep.github.io/night-market-agents/lantern_lane_guide) | 98 | — | NET-10 |
| [LicenseLedger](https://kevin9327.github.io/license-ledger/license_ledger) | 98 | — | LNK-02 |
| [Speciate](https://machmoon.github.io/speciate/speciate_lab) | 98 | — | NET-10 |
| [Second Helping](https://second-helping-delta.vercel.app/second_helping) | 98 | — | NET-10 |
| [Harborlight Library of Things](https://harborlight-2nu.pages.dev/harborlight) | 98 | — | NET-10 |
| [Harborlight Repair Café](https://repaircafe.pages.dev/repaircafe) | 98 | — | NET-10 |
| [Face Value](https://namkg-blip.github.io/face-value/face_value_check) | 98 | — | NET-10 |
| [Brightcoat Finishing (Lot Trace Chain)](https://brightcoat-finishing.pages.dev/brightcoat_lots) | 98 | — | NET-10 |
| [Kestrel Powder Co. (Lot Trace Chain)](https://kestrel-powder.pages.dev/kestrel_powder) | 98 | — | NET-10 |
| [Northbar Steel (Lot Trace Chain)](https://northbar-steel.pages.dev/northbar_coils) | 98 | — | NET-10 |
| [GridShift Desk](https://gridshift-desk-262249810904.us-central1.run.app/gridshift_desk) | 98 | — | NET-12 |
| [CarbonPulse Oracle](https://carbonpulse-oracle-262249810904.us-central1.run.app/carbon_oracle) | 98 | — | NET-12 |
| [ArcadeGuild](https://joyy28879-netizen.github.io/indie-arcade-agentic/arcade_concierge) | 98 | — | NET-12 |
| [CommonTable](https://commontable.pages.dev/commontable) | 98 | — | NET-10 |
| [Knot Verified](https://connectknot.com/verified/knot_verified) | 98 | — | NET-12 |
| [Resilient Open Web Concierge](https://knot-verified-concierge.pages.dev/resilient_concierge) | 98 | — | NET-10 |
| [Open Agentic Guard](https://xgbtxy.github.io/open-agentic-guard/open_agentic_guard) | 98 | — | NET-12 |
| [Shutdown Clerk](https://shutdown-clerk.pages.dev/shutdown_clerk) | 100 | — | — |
| [Plainly (agentic edition)](https://sainath998.github.io/plainly-agent/plainly_document_helper) | 100 | — | — |
| [Agent Customs](https://montbaga.github.io/agent-customs/agent_customs) | 100 | — | — |
| [Three Numbers](https://ledenti.github.io/trois-nombres/three_numbers) | 100 | — | — |
| [Retrofit](https://retrofit.thecreativetoken.com/retrofit_guide) | 100 | — | — |
| [Brief Desk](https://agenticsystemcore.com/desk/brief_desk) | 100 | — | — |
| [Trip Relay](https://pham-canh.github.io/trip-relay/skyline_air) | 100 | — | — |
| [Holovessel 络宇](https://aphrogenes.com/holovessel/holovessel) | 100 | — | — |
| [OpenRFQ Procurement Desk](https://lab-buyer.komalvardhan.com/procurement_desk) | 100 | — | — |
| [Readout](https://trial-readout.pages.dev/drug_catalyst_explainer) | 100 | — | — |
| [SpendLens Desk](https://lenhihaoseo.github.io/spendlens-desk/spendlens_advisor) | 100 | — | — |
| [Lingo Bridge](https://lingo-bridge-271272218381.us-central1.run.app/lingo_bridge) | 100 | — | — |
| [Gatehouse](https://zuhairhalawa.github.io/gatehouse/gatehouse) | 100 | — | — |
| [Pinned](https://kaushik-srinivasan.github.io/pinned/pinned_index) | 100 | — | — |
| [NetTriage](https://nettriage.nettriage.workers.dev/net_triage) | 100 | — | — |
| [Lot Trace Chain — Ridgeline Enclosures](https://ridgeline-enclosures.pages.dev/ridgeline_trace) | 100 | — | — |
| [Ankommen arrival desk](https://ankommen-desk.pages.dev/arrival_desk) | 100 | — | — |
| [QuakeShield Desk](https://ngominhtam1998.github.io/quakeshield-desk/quakeshield_desk) | 100 | — | — |
| [RecallDesk](https://webinstudio-plugins.github.io/recalldesk/recall_desk) | 100 | — | — |
| [One Notice](https://one-notice.sweet-mode-34ca.workers.dev/one_notice) | 100 | — | — |
| [Soi](https://soi-light-table.pages.dev/soi) | 100 | — | — |
