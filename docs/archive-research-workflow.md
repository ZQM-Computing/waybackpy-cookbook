# Wayback research workflow: querying captures and citing archived pages

> **Evidence boundary.** This page is design guidance written from the
> upstream waybackpy and Internet Archive CDX model. It is not
> runtime-validated in this repository: the only runnable pattern here is
> the offline timestamp-conversion fixture in `examples/pattern.py`, which
> needs no waybackpy package, network, or Internet Archive account. Verify
> method names and service behaviour against the waybackpy release you pin
> and the archive's current usage policies before running live queries.

## Two different operations: asking and saving

Working with the Wayback Machine splits into two operations that should not
be blurred. Querying asks what captures already exist for a URL: when they
were taken, what status they returned, and whether the content changed
between captures. Saving asks the archive to capture a URL now, creating a
new snapshot. Querying is read-only research; saving is a publication act
with consequences — the snapshot becomes part of a public archive — so it
needs a deliberate decision, especially for URLs containing tokens, personal
data, or unlisted paths. Never submit a URL with credentials or session
parameters embedded in it: archiving it preserves those secrets in public.

waybackpy wraps both operations in a small Python API centred on a URL
object: you can ask for the oldest capture, the newest capture, the capture
nearest a given time, iterate the capture history, and request a save. The
underlying data source for history queries is the archive's CDX index, which
returns one record per capture with fields including the fourteen-digit
timestamp, the original URL, the HTTP status code, the content digest, and
the MIME type. Understanding those fields matters more than memorising
method names, because every research question reduces to filtering them.

## Reading capture history critically

A capture record proves that the archive's crawler received a response for
that URL at that time; it does not prove the page looked a particular way to
a human, because embedded resources — images, scripts, stylesheets — are
captured separately and may be missing, later, or blocked. A 200 status in
the index can still be a soft error page, a redirect chain that ended
somewhere unexpected, or a bot-wall interstitial. Conversely, a redirect
status with a captured target is often the interesting evidence. Read the
status codes, follow redirects deliberately, and open the actual snapshot
before quoting it.

The digest field is the researcher's friend: captures with identical
digests have identical payload content, so collapsing history by digest
turns hundreds of captures into the handful of distinct versions that
actually existed. That is how you answer "when did this page change" without
fetching every snapshot. The offline fixture in this repository converts a
CDX timestamp into ISO form and carries the original URL and status code —
the minimal record to log per capture you rely on. Extend it in real work
with the digest and the full snapshot URL, so another researcher can
retrieve exactly the capture you cited.

Timestamps are UTC and record when the capture was taken, not when the
content was published; a page captured in March may carry January content
that simply was not crawled earlier. Absence of captures proves only that
the crawler did not visit, not that the page did not exist. Both points
belong in any write-up that uses archive evidence, because readers routinely
over-read both.

## Query discipline and rate limits

The CDX index supports filtering by status code, MIME type, and date range,
and collapsing by digest or URL key; use those server-side options instead
of downloading an entire history and filtering locally. For a heavily
captured URL, an unbounded history query is large and slow, and the archive
is a shared public resource with rate limits that exist for good reason.
Cache query results, add delays between requests in batch work, identify
your traffic honestly, and back off when the service asks you to. If a
research task needs bulk data, look at the archive's bulk access options
rather than scripting around limits. Reproducibility and politeness point
the same way here: record the exact query, its date, and the records it
returned, so the work does not need to be re-run against the live service to
be checked.

URL normalisation decides what you find. The index keys captures by a
canonicalised URL form, so scheme, trailing slashes, default ports, and
query-string ordering can split one page's history across several keys.
Query the variants you care about, and when a page "has no captures", check
whether it moved hosts or paths before concluding anything.

## Saving pages responsibly

Requesting a save is appropriate for public pages you have a reason to
preserve: your own publications, cited sources at risk of disappearing,
public notices. It is not a way to publish private material, to launder a
leaked URL into a citable source, or to archive around a site's access
controls; captures respect robots exclusions and removal policies, and a
save request guarantees neither capture nor permanence. After requesting,
verify that a capture actually landed and contains the expected content,
and record its timestamp URL. A save that captured a consent wall or an
error page is not evidence of the page you meant to preserve.

## Ethics, privacy, and citation

Archived pages can contain personal data that the original publisher later
removed. Finding it in the archive does not settle whether republishing it
is right; apply the same judgement you would to any sensitive source, and
use the archive's exclusion and removal processes where they apply rather
than treating snapshots as loopholes. Cite captures precisely: original URL,
capture timestamp, snapshot URL, and access date, with the digest when the
exact version matters. State what the capture does and does not establish.
Handled that way, the Wayback Machine is strong evidence about what a
server returned at a moment in time — and handled loosely, it is a machine
for confident mistakes. The difference is entirely in the workflow.
