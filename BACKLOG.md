# PA2 • sole project owner • estimates in person-hours

#5 Database design in progress. #6 Django scaffold implemented. R1 passed locally, PostgreSQL remains open.

ID|Work and acceptance evidence|Links|Needs|Hours
---|---|---|---|---
B1|P0 Grant organizer rights and create club. Reject student creation.|F1-2 T1-2|#6|3
B2|P0 Publish future event. Reject zero seats and foreign club.|F4 T4|B1|4
B3|P0 Run race on PostgreSQL. Verify cancellation and owner list.|F6-8 F10 T6-8 T10|#5 #6|4
B4|P0 Rehearse search to roster twice and save logs.|F5 T5|B2 B3|3
B5|P1 Add membership, club filter and attendance counts. Match fixture.|F3 F5 F9 T3 T5 T9|B4|9
B6|P0 Review access, run CI and tag passing build.|N1 T11|B5|6
B7|P1 Measure load and security. Save timings and access matrix.|N1-2 T11-12|B6|14
B8|P1 Pilot and report paired timing and completion rates.|N3-4 T13-14|B7|15
B9|P0 Rebuild cleanly, verify deployment and defend release.|F1-10 T1-10|B8|24
