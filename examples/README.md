# Examples

All logs here are invented.

| Log | Lines | What to look for |
|---|---:|---|
| [release.log.txt](release.log.txt) | 248 | One failed test, and a warning not to deploy |
| [missed-value.log.txt](missed-value.log.txt) | 164 | A miss: one request over the limit gets hidden |
| [mosaic.log.txt](mosaic.log.txt) | 159 | One cracked tile among 150 good ones |

Run them from the project folder:

```sh
wjnscript audit examples/release.log.txt
wjnscript audit examples/mosaic.log.txt --task "Which tile needs a replacement?"
```

`wjnscript demo` shows the first one without any file.

[batch.json](batch.json) and [batch-map.json](batch-map.json) are seven invented review sheets, one agent's answer to them, and the list of places, for `wjnscript batch`. [relay.json](relay.json) and [form.json](form.json) are handovers for `wjnscript relay` and `wjnscript resolve`. [How to run them](../talk/README.md#try-the-program)

## A miss

```sh
wjnscript audit examples/missed-value.log.txt
```

The limit is 250 ms. Request 094 took 262 ms, and the view does not show that row. The note at the end gives the range `001..262`, so you can tell that something went over, but not what. [First tasks](../docs/first-tasks.md#2-fix-the-262-ms-miss) explains why.
