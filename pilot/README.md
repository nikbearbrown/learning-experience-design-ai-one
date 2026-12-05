# Peer protocol and synthetic pilot

1. Compare both delivery routes to the [same canonical case card](../module/case-card.md), including fact order, reference access, and open response fields. Write any discrepancy before solving it.
2. Have a peer read the screen/text path and complete it using a keyboard, no verbal repair. Separately try paper. Leave Reason blank once. Identify the blank field without giving a correct answer, preserve Route, and allow resubmission.
3. Verify that the actual facilitator received both fields. Score comparable responses with the [same rubric](../module/rubric.md).
4. Record access, prompt parity, submission, and criterion evidence on separate lines. Retest a repaired route before interpreting earlier omissions. A paper rehearsal cannot certify an actual screen path.

## Four trace rehearsals

| Trace | Disposition |
| --- | --- |
| Equivalent prompt, response never arrives | Delivery issue; transfer unknown |
| Alternate says tag unchecked, latch intact, response arrives | Decisive fact absent; parity issue; transfer unknown |
| Known tag missing, latch intact; response inspection because box wet | Equivalent and delivered; 1/2, criterion unmet |
| Fresh known tag present and latch intact; response shelf, cites both | Equivalent and delivered; 2/2, criterion met |

Run `python3 pilot/replay.py` from the repository root (Python 3.9+). The [six pilot records](records.csv) are stipulated examples, not collected from people. The script checks counts, missing-outcome bounds, and decision states. It does not operate a browser, test an editor or assistive technology, grade free text, or measure an intervention.
