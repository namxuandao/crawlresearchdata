# AGV3 Technical Documentation

This folder contains frozen technical documents for AGV3 automation.

Operating mode:
- Manual-run first (no default scheduler).
- One trigger can execute the full pipeline end to end.
- Development build/run is Python-native (no Docker required).

Start here:
1. `TRD_AGV3_00_IMPLEMENTATION_BACKLOG_v1.0.md`
2. `TRD_AGV3_01_TECH_STACK_DECISION_v1.0.md`
3. `TRD_AGV3_02_P0_CODE_SKELETON_v1.0.md`

Module sequence:
1. `M01_Ingestion`
2. `M02_Enrichment`
3. `M03_Scoring_Reasoning`
4. `M04_Routing`
5. `M05_Human_Review`
6. `M06_Output_Activation`
7. `M07_Governance`

Read order:
- Read backlog and stack decision first.
- Then read M01 to M07 in sequence.
- Use the P0 skeleton doc when starting implementation.
