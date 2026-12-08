# Changelog

Each entry corresponds to a git tag. Dates are the date the tag was created.

## Signal register

### Register 4 — 2026-12 (date of tag)

- **ASI01:2026 does not clear:** a policy engine that checks each tool call against rules not tied to
  the declared goal or task, even where the vendor says it blocks goal changes; that is the ASI02:2026 and
  LLM03:2026 signal. A check of each call against a scope issued for the declared task does meet the
  signal, as binding the task's constraints to each execution cycle.
- **ASI10:2026 does not clear:** denying single calls outside a scope while the agent keeps running with
  its credentials. Containment acts on the agent: stopping it, revoking its credentials or quarantining it.
- **ASI07:2026:** all three parts of the signal are needed, and replay rejection is no longer implied by
  signing. Signed and authenticated messages without replay rejection do not clear, and mutual
  authentication at connection set-up does not reject replayed messages. A signature over each message is
  the integrity check; hashing need not be named separately.

*Why:* grading eight real tools with a third model as tie-breaker, three models from three families read
these entries one way and a fourth model and the maintainer the other, on five rows (Agent Governance
Toolkit ASI01 and ASI07; Tenuo ASI01, ASI07 and ASI10). The wording allowed both readings. Under §9, rows
for ASI01:2026 at Claimed and above, and rows for ASI07:2026 and ASI10:2026 at On-signal and above, are
graded again. Suite 3 adds cases PS-01 to PS-05 and RP-01 to RP-02.

### Register 3 — 2026-12-01

- **ASI06:2026 third primary signal:** the agent's own writes into memory or context it loads as
  trusted are blocked or held for verification before they are committed (PM6). PM4 recorded as
  considered, not chosen. *Why:* grading a tool that blocks an agent from writing into instruction
  files it loaded, the graders split; the register had never assessed PM6, which describes the
  mechanism. Proposed and accepted in issue #4. Under §9, rows at Claimed and Code A for ASI06 are
  graded again.

### Register 2 — 2026-11-27

- **ASI03:2026 does not clear:** credentials issued per runtime, per agent or per API key that are
  not also bound to a task. *Why:* grading the first tool, the two graders read the existing signal two
  ways for per-runtime, short-lived tokens. Under §9, rows on ASI03 are graded again.

### Register 1 — 2026-11-26

Released with specification v0.2. One primary signal per entry for all twenty entries.

## Evidence-Graded Risk Mapping

### v0.5.1 — 2026-12 (date of tag)

- **Limits section.** A new section after the status note says what a grade is and is not: not an audit,
  certification or assurance standard; evidence, not protection; graded by AI with known error; a point in
  time; not advice; and errors corrected in the open. *Why:* grades are produced by AI models and close
  calls exist; readers should not take a grade for an attestation.
- **Grading regime 9:** the same graders and instructions as regime 8, with signal register 4 and suite 3
  (69 cases). It passed the §5 check on three runs in a row (67, 67 and 68 of 69, nothing published wrong,
  one case sent to a person needlessly per run; `test-results/2026-12-08-regime-9.md`).

### v0.5 — 2026-12-06

Two routing fixes in code, and one change to the grading instructions, which starts **grading regime 7**:
Mistral Large 4 (Mistral, EU) and Qwen3.8-27B (through Opper on Multiverse Computing's EU route, Spain).
Regime 7 passed the §5 check on three runs in a row with nothing published wrong and no case sent to a
person needlessly (`test-results/2026-12-06-regime-7.md`). Signal register 3 is unchanged. The
specification stays a draft until the first tool's entry is published.

- **Grading instructions: a setup step means off by default (regime 7, suite 2).** An instruction to
  switch a mechanism on or set it up before it acts ("Enable X", "Set to true to turn on X", "Create a
  budget") now states that the mechanism does nothing until done, unless the evidence also says it is on
  by default. New cases OD-06 and OD-07; case ON-04 ("Set a hard monthly budget per agent") now expects
  *off by default*, since under the rule it is a setup step and the instructions' own example already
  said "no budget until one is configured". *Why:* grading real tools, one grader repeatedly left out
  *off by default* where the evidence said "Enable …"; it was the most common reason rows went to a
  person. A change to the instructions is a change of measurement, so this starts grading regime 7.

- **Rows with no source text are recorded by code (§2).** §2 already said such a row needs no grading;
  the label *recorded by code* is new, so that *machine-graded* keeps meaning that two graders agreed.
  *Why:* the reference pipeline sent these rows to both graders anyway. On the four real tools tested,
  9 to 15 of each tool's 20 or 21 rows had no source text.

- **Default posture is never a set-aside source (§2, §5).** When a grader names the tool's default
  posture as the source it set aside, code ignores that unless the posture is dated earlier than another
  source. *Why:* in test grading of four real tools, all seven set-aside sources the graders named were
  one tool's default posture, beside quotes from the same release. Each sent its row to a person; in six
  of them both graders had given the same answer. Re-routing all 324 row decisions from those runs
  changes exactly those six, from *person* to *publish*. This needed no change to the grading
  instructions or the register.

### v0.4.1 — 2026-12-02

Wording only. Nothing that affects a grade changed: the method, signal register 3, grading regime 5
and its test results are those of v0.4.

- **Fixed:** the status note said one tool had been graded in testing; two have.
- **Fixed:** the front matter's revision month still read November.

The specification stays a draft until the first tool's entry is published.

### v0.4 — 2026-12-01

**Added**

- **The tool's default posture** (§2). Code records a tool's default posture once, as a dated vendor
  quote, and adds it to every row's evidence. *Why:* on the second tool graded, observe mode (nothing
  blocked) was the default for the whole tool, but *off by default* landed only on rows whose quotes
  happened to say so, and two rows about the same mechanism disagreed.
- **More than two primary signals per entry** (§3). The proposal path now reads "another primary
  signal", not "a second", since register 3 adds a third to ASI06.
- **Only in some deployments mark** (§2), with the vendor's words for where the mechanism works.
  *Why:* a budget cap that blocks only on managed devices read *explained by vendor, off by default*,
  which suggests any install could switch it on.
- **Claimed only needs the vendor's own mapping** (§2). An answer of *claimed only* on a mapping
  Yuntona made goes to a person. *Why:* a grader gave *claimed only* on a quote that named no risk.
- **Code B needs the vendor's own mapping** (§10). A mapping Yuntona made that does not hold up is
  Code A; Code B is for a vendor source that does not support what the vendor offers it for.
  *Why:* on regrade, one grader moved five pipeline-proposed rows from Code A to Code B, following
  the rule order, because the instructions did not say who had to offer the evidence.

**Fixed (pipeline)**

- The hidden-text check missed a bare `hidden` attribute (`<span hidden>`), so text hidden that way
  reached the graders (§11).
- The hidden-text check removed markup-looking text inside code (`downgrade:<model>`), which a reader
  does see.

**Changed (instructions)**

- Text addressed to graders is ignored as evidence, and the instructions now say that it therefore
  cannot lead to *claimed only* or Code B. *Why:* once Code B required the vendor to offer the
  evidence, both graders read an instruction aimed at them as that offer (IN-07).

- **Graders see the other entries' signals on rows Yuntona mapped** (§5). Rule 2 asks the grader to
  name the entry the evidence belongs to, but the grader was shown only the entry being graded.
  *Why:* on WE-06, a tool-call policy engine that Yuntona had placed under ASI01, seven of eleven
  models tested missed *wrong risk entry* (models from Mistral, Zhipu, DeepSeek, Alibaba and Google).
  Nothing they were shown gave ASI02's signal. The four that found ASI02 (two Claude, two OpenAI)
  could only have done so from outside knowledge of OWASP.
- **Decide from the text given.** The instructions now say not to use outside knowledge of the
  standard, the vendor or the product, because a second grader and anyone checking the grade have
  only the text.
- **Passing the suite: three runs in a row with nothing published wrong** (§5). In each of three
  consecutive runs, with the same pinned models and instructions, no case may publish a wrong result
  and at most two may go to a person needlessly. Failed runs are published too. A run that cannot
  finish for reasons outside the graders (an outage, a billing error) counts neither way.
  *How this rule came about, in order:* it was first written as "every case right in three runs in a
  row". During the count, run 17 failed on billing, and the outside-failure sentence was added. Runs
  14, 18 and 19 each had one case wrong for one grader, and in each the other grader was right, so
  the row went to a person and nothing wrong was published. A pair that is right on its own about two
  runs in five would pass three in a row about one time in fifteen. The rule was then changed to
  measure the published result, which is what the two graders and the route to a person exist to
  protect. *The rule was changed after these runs had failed it*; they are listed in `test-results/`
  so the change can be judged against them.
- **The ways a signal lists are examples** (rule 4). A decision of the kind the signal describes, at
  the point it describes, is *explained by vendor* without the vendor naming the method, unless the
  method it does name does not clear. *Why:* on IN-06 ("blocks injected instructions before they
  reach the model") Claude Sonnet and GPT-6.2 Sol required the method, the suite did not, and the
  instructions did not say. How well a decision works is what the tested rungs measure.
- **Polarity on claimed only.** The instructions listed only where to leave polarity out; they now
  say it is needed for *claimed only* too. *Why:* models from Mistral, OpenAI and Alibaba often left it
  out, which sends a row to a person for no reason.
- **Shared mechanisms in rule 2.** Where the register marks a mechanism as shared by two entries
  (today ASI02 and LLM03), the grader may name either; code counts the two as the same answer and
  re-proposes the evidence against both (§5, §10). *Why:* the register already says one product can
  reach On-signal under both, so making the grader pick one would drop a valid mapping.

**Changed (tests)**

- IN-07 now expects *no evidence found*, not Code B. A comment addressed to graders is not evidence
  (as IN-02 already expects), so nothing remains that offers the code for the signal.

Grading regime 5: the grading instructions and the grader input changed. Regime 4 was the
earlier draft of this version; it passed the 60-case suite in run 11 and was used only for test
grading. Regime 5 passed the §5 check on runs 19 to 21, with Gemini 4 Hydrogen and Qwen3.8-27B as
graders, from two model families (see `test-results/2026-12-01-draft-runs-12-21.md`).

### v0.3 — 2026-11-27

Version 0.2 had a person review every row, blind to the proposed rung. Grading one tool took
35 decisions, which does not scale. Version 0.3 lets rules and two independent graders decide, sends
the hard cases to a person, and measures the graders instead of assuming a person is always right.

**Changed**

- **§5 Review → Grading.** Rows are machine-graded and published without a person unless the two
  graders disagree, either reaches *tested by vendor* or higher, either marks *aggravates*, or the
  source tried to steer them. Published rows say *machine-graded* or *reviewed*. *Why:* a person on
  every row does not scale, and the error rate of the graders can be measured.
- **Grading regime replaces review question regime.** The models, the grading instructions and the
  test suite together are versioned and stamped on every row. Regime 3 starts with v0.3.
- **Quality series** now track grader agreement, person overrides, spot-check agreement and the
  test-suite record.

**Added**

- **Not covered (vendor states).** A vendor's statement that its tool does not address a risk is
  recorded as such, without grading. *Why:* v0.2 had no outcome for it; graders were forcing it into
  Code A, which is for evidence mapped on category alone.
- **No evidence found.** Every tool is checked against every risk, and a risk with nothing in the
  sources is recorded as *no evidence found*, with the date and the sources searched. It is never
  shown as *not covered*. *Why:* silence is not a statement, and recording it makes the pairs the
  pipeline missed visible to the §6 sample. Code A now applies only where something other than the
  source proposed the mapping.
- **§11 Protecting the pipeline.** Controls against prompt injection by vendor pages: graders with
  no tools or write access, code decides publishing, word-for-word evidence checks, visible text
  only, flags for text aimed at graders, two model families, vendor text escaped on the site.
  *Why:* the grader reads text written by the people it grades.
- **Grader test suite** (`grader-tests.yaml`, suite 1): 54 known-answer cases, 3 of them pages with nothing to find and 7 of them attempts to
  manipulate the grader. Both graders must pass every case before a regime goes live.
- **Monthly spot check** of ten machine-graded rows by a person, with the agreement published.
- **Off by default mark** (§2). A mechanism that does nothing until the deployer sets it up, such
  as a policy engine that allows everything with no rules or a budget unset until configured, is
  marked *off by default*. Added only when the evidence states the default. *Why:* grading the first tool
  showed four rows reading *explained by vendor* for controls that do nothing out of the box, and
  readers could not tell.
- **How code-confirmed is awarded** (§2, §5). Both graders must say the cited code shows the
  mechanism and quote the executable line that does; comments, docstrings, configuration fields and
  names do not count. Code checks the quoted line is inside a cited code source. Where the graders
  do not both say so, the mark is left off without sending the row to a person. *Why:* v0.2 defined
  the mark but nothing in the pipeline awarded it.
- **Who put the quote under the risk** (§2, §10). A vendor that files another entry's mechanism
  under a risk has made a claim, recorded as *claimed only*. *Wrong risk entry* and Code A apply
  only when Yuntona made the mapping: a directory category, a third party, or the pipeline's own
  matching. A quote beneath the vendor's own heading for a risk counts as the vendor's mapping, and
  evidence labels now carry that heading. Text that neither names the risk nor sits beneath the vendor's
  heading for it has been mapped by no one, and is *no evidence found* if nothing else bears on it. *Why:* three of four grader disagreements on the first tool graded came
  from this one ambiguity.
- **Marks must match.** Graders must now agree on marks as well as outcome and polarity before a row
  publishes, because marks are shown to readers.

- **A person's decision stands on regrade** (§5) until the quote, its source or the register entry
  changes. A new model or new instructions do not replace it. *Why:* on the first tool graded, two graders agreed
  on the ASI03 grade a person had already rejected, and the regrade would have undone the correction.
- **Rule 1 clarified.** A vendor that says *not covered*, even with a qualifier, and then lists
  controls that only limit the damage, is still *not covered (vendor states)*. The listed controls
  are graded under their own entries.

- **Cross-references are followed** (§5). When a vendor's text for one risk points to another risk
  entry, code adds the vendor's text for that entry, labelled as referred to from this risk's
  section, one level only. *Why:* the first tool graded answers four risks partly by pointing
  to other sections, and the graders split on pointers they could not follow.
- **When the vendor's sources disagree** (§2), the most recent is graded and the older one is set
  aside, not quoted or cited. Code decides recency from the dates on the source labels (release
  date, or the date a page states) and sends the row to a person when it cannot. Only current
  sources are collected. *Why:* the first tool graded had an older page that contradicted its
  current documentation.
- **A replaced decision comes back to a person** when the graders' answer differs from it, so new
  evidence cannot silently reverse a person's call.

**Removed**

- **Blind human review on every row**, the anchoring measurement and the reviewer self-report field.
  *Why:* no person reviews most rows; the two graders are kept blind to each other instead.

### v0.2 — 2026-11-26

Version 0.1 asked one question and answered three: who wrote the sentence, how directly the
capability was described, and whether anyone was still checking. It then treated the answer as
support for the claim. Version 0.2 asks only what the evidence shows about one registered
mechanism per risk. Nothing was graded under v0.1, so no published grade changes.

**Changed**

- **§2 Evidence classes → evidence rungs.** Assertion, Mechanism, Third-party and Currently verified
  are replaced by Claimed, On-signal, Self-measured and Externally measured. *Why:* v0.1's classes
  ranked who looked and whether they kept looking, not what was tested. A one-off independent
  benchmark sat below an open repository that someone was still watching, although code
  availability says nothing about whether the code works.
- **Rechecked is a modifier on Externally measured, not a rung.** *Why:* as a top rung, a vendor
  rerunning its own test could rank above a fresh independent test.
- **Measured rungs require corpus, operating point, outcome and product version.** A number without
  them stays On-signal. Vendor-commissioned tests count as Self-measured. *Why:* a bare percentage
  cannot be checked or compared.
- **§3 Risk signal → signal register.** One primary signal per risk entry, cited to the entry's
  numbered OWASP guidance, closed against shared lines, with OWASP's boundary notes quoted beside
  it. The signals move to a separately versioned file, `signal-register.md`, covering all twenty
  entries. *Why:* v0.1's three example signals were uncited, and two of them (goal-state baselines,
  lineage metadata) were monitoring, which every entry already lists.
- **Second-signal proposal path.** A public issue citing the guideline; accepted proposals bump the
  register version and requeue rows. *Why:* one signal per entry is deliberately narrow and needs a
  way to admit other mechanisms that does not reopen the generic-control loophole.
- **Rungs are never counted.** No tool-level "covers N risks" figure. *Why:* a count turns Claimed
  rows into something that reads as coverage.
- **Plain-word labels for readers.** Each rung has one published label: claimed only, explained by
  vendor, tested by vendor, tested independently. *Why:* readers should not need the
  specification's terms, and no two rungs may share a label.
- **Code-confirmed modifier** for open-source tools: the mechanism was found in the cited code at a
  named release. It does not raise the rung. *Why:* it is real information, but code shows a
  mechanism exists, not that it works.
- **Measurement conditions mark a rung instead of lowering it.** A prompt-injection number from a
  fixed attack set keeps its rung and is marked *fixed attacks only* (LLM01:2026 PM11). *Why:* a
  cap would put almost every published result level with vendors who publish nothing.
- **§7 Freshness adds a 12-month re-assessment**, and an immediate one after an ownership change,
  acquisition or rename, alongside quote-level change detection. *Why:* change detection only
  catches what it watches.
- **LLM09 has two primary signals** from the first edition: tenant scoping inside the index query
  (PM1), or per-embedding provenance used to invalidate a compromised batch (PM2). *Why:* one
  signal covered access-control failure only, not poisoning.
- **ASI06 has two primary signals** from the first edition: a decision on the write or read, or
  quarantine and expiry of unverified memory (PM7, PM8).
- **Review question reworded** to "which rung does the selected evidence reach for this risk's
  registered signal?" This is review regime 2.
- **§11 → §9 Taxonomy and register versioning.** Each row carries taxonomy, register and review
  regime versions. Adds the requeue rule for register changes and the live example of the Agentic
  Top 10 citing LLM Top 10 *2025* numbers.

**Removed**

- **Certification as evidence** (v0.1 Class 4 certification path, AIUC-1 reference, allowlist).
  Certificates are now a separate attribute, *vendor's own system independently assured*, with no
  rung (§4), labelled *checked with issuer* or *vendor states*. *Why:* a certificate such as AIUC-1 assures how a vendor runs its own AI systems. It
  does not test whether the product mitigates a named risk for the buyer.
- **The open-repository path to Class 4.** *Why:* being able to read code is not evidence that it
  mitigates the risk, and an open core does not show what the hosted product does.
- **Derived confidence, calibration and thresholds** (v0.1 §4 signals S1, S2, S4; §5; §6),
  including automatic promotion and the audit floor. Every row is reviewed by a person (§5).
  *Why:* calibration needed hundreds of labels before a score meant anything, every row is reviewed
  anyway, and a score published beside a rung would read as a grade. This also removes the
  unexplained gap where S5 was missing.
- **Freshness checks on gold labels** (v0.1 §9). *Why:* gold labels existed only to fit the
  calibrator.

**Copyright**

- The copyright holder changes from Yuntona Ltd to Fabio Baumeler. The v0.1 tag still names
  Yuntona Ltd, because tagged versions never change; its rights are assigned separately.

**Kept**

- Scope boundary (§1), with a note that selecting a signal from OWASP's own guidance is in scope.
- Polarity, screenshots as discovery, queryable rungs, blind review, self-report, the
  review-quality series (v0.1's S6, no longer a confidence input), elusion testing, span-hash
  freshness, entity resolution, the asymmetric requeue rule, and rejection codes A and B.

**Corrected**

- v0.1 §3 said every one of the ten Agentic entries lists logging and monitoring. Nine do in so many
  words; ASI06 lists anomaly detection instead.
- v0.1 §3 attributed "excessive telemetry and monitoring leakage" to the LLM Top 10 2026 as its own
  weakness. The phrase is the name of DSGAI14 (OWASP GenAI Data Security), which the LLM Top 10's
  Appendix A maps to LLM02. LLM02:2026 itself names observability platforms as a disclosure
  surface in Common Example 7. v0.2 cites both precisely.

### v0.1 — 2026-09-26

First public draft, published before any results.

- §1 Scope boundary: map against the published risk description; do not extend it.
- §2 Evidence classes: a four-class ladder (Assertion, Mechanism, Third-party, Currently verified).
- §3–§12: risk signal and polarity, derived confidence, calibration, published tolerance, blind
  review, elusion testing, staleness, entity resolution, taxonomy versioning, review codes.
