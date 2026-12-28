## Where the decisions went

The kiln and gem histories account for all seven of Astra’s net losses. Five came from the kiln alone. Eight gloss readings and seven thickness records were inside ordinary table runs. The distinguishing facts were their values, so the ledger omitted them. In the gem job eight full inspection rows disappeared, including the timestamp of the second passing run. See the [source inspection](../../r5_collision.py).

The shorter Sol reply for job 9 has 19 entries. It appears to skip the duration at position 10, shifting subsequent answers. We kept the preregistered positional grade. Even giving Sol every point on that job would only bring its result up to 194/200. Astra returned 20 answers on every job and still missed the threshold.

### A proof about this view

Rill Blue has a 7.0 mm limit. In the original, record N31 says 7.3 mm, so its excess is 0.3 mm. Change just that reading to 7.9 mm in memory and the correct answer becomes 0.9 mm. The views are byte-for-byte identical. Run `python r5_collision.py` to check both cases and count the missing inserted lines.

A reader with the same question and the same view has the same answer distribution in both worlds. The two correct answers are mutually exclusive. Their probabilities sum to at most one, so under equal odds even a randomized reader succeeds at most half the time on this pair. A reader that can retrieve the measurement has different information. This is a limit of the frozen view alone.

The 20% budget was not exhausted. The four-counter limit allowed substantially more evidence than this view used. No result here shows that a better selector could not keep the measurements, or that current technology has reached a universal limit.
