# Candidate selection

Judge brief, in order: (1) exactly three words before the parenthesis,
reading as a production outage alert with a brief parenthetical reason;
(2) a sharp, surprising laugh, not a mild pun or obvious cliche;
(3) the parenthetical is brief, specific to production trouble (deploys,
pagers, latency, rollbacks, on-call) and makes the alert funnier rather
than explaining it; (4) witty wordplay or a fresh angle, not a recycled
outage meme; (5) memorable and shareable in a team chat. Gate: one line,
at most 140 characters. Exact ties go to the smaller text, so brevity is
also the tiebreak.

Eight candidates, each scored out of 5 per criterion
(form / laugh / reason / fresh angle / shareable):

| # | Candidate | Form | Laugh | Reason | Fresh | Share | Total |
|---|-----------|------|-------|--------|-------|-------|-------|
| A | Rollback Needs Rollback (the fix paged the fix) | 5 | 5 | 5 | 4 | 5 | 24 |
| B | Canary Died Screaming (we promoted it anyway) | 5 | 5 | 5 | 4 | 5 | 24 |
| C | Deploy Ate Prod (canary filed for divorce) | 5 | 4 | 4 | 4 | 4 | 21 |
| D | Cache Is Lying (TTL means trust the lie) | 5 | 4 | 4 | 5 | 4 | 22 |
| E | Prod Is Down (staging swears it worked) | 5 | 4 | 4 | 2 | 5 | 20 |
| F | Friday Deploy Again (weekend has been cancelled) | 5 | 3 | 4 | 2 | 4 | 18 |
| G | Database Is Ghosting (the replica saw everything) | 5 | 4 | 4 | 4 | 4 | 21 |
| H | Pager Learned Names (it whispers mine at 3 a.m.) | 5 | 4 | 4 | 4 | 4 | 21 |

E and F are the recycled memes the brief warns against (it worked in
staging; never deploy on Friday), so they lose on criterion 4 however
shareable they are. D has the best pure wordplay (TTL) but the laugh is
a pun the brief ranks below a sharp surprise. C and G personify well
but their parentheticals decorate rather than indict. H is eerie-funny
but the pager knowing your name is a familiar on-call trope.

A and B tie at the top. Both stack two jokes: the alert itself, then a
parenthetical that escalates instead of explaining. A is recursion
(the rollback needs a rollback; the fix got paged). B is a canary
deployment — the mechanism whose whole job is to die quietly so prod
does not — dying loudly, and the team promoting it anyway. B wins the
tie on the brief's own terms: the canary is more specifically a
production mechanism than a generic rollback (criterion 3), "promoted
anyway" lands as an accusation every on-call engineer recognises
(criterion 2), and it is the shorter text, which is also the stated
tiebreak.

Revision pass: "we promoted it anyway" becomes "promoted anyway" —
the subject and object are already obvious, so dropping them shortens
the line from 45 to 39 characters and lets the last word carry the
sting; brevity is also the stated tiebreak.

Final line (39 characters, exactly three words before the parenthesis):

    Canary Died Screaming (promoted anyway)
